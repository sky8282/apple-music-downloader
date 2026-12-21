package media

import (
	"encoding/binary"
	"errors"
	"fmt"
	"math/bits"
)

const (
	alacTagSCE = 0
	alacTagCPE = 1
	alacTagCCE = 2
	alacTagLFE = 3
	alacTagDSE = 4
	alacTagPCE = 5
	alacTagFIL = 6
	alacTagEND = 7

	alacQBShift       = 9
	alacQB            = 1 << alacQBShift
	alacMMulShift     = 2
	alacMDenShift     = 6
	alacMOff          = 16
	alacBitOff        = 24
	alacMaxPrefix     = 9
	alacMaxMeanClamp  = 0xffff
	alacMeanClampVal  = 0xffff
	alacMaxRunDefault = 255
)

type AlacDecoder struct {
	FrameLength uint32
	BitDepth    uint8
	PB          uint8
	MB          uint8
	KB          uint8
	Channels    int
	MaxRun      uint16
	SampleRate  uint32

	predBuf    []int32
	mixBufU    []int32
	mixBufV    []int32
	shiftBufU  []uint16
	shiftBufV  []uint16
	channelBuf [][]int32
}

func NewAlacDecoder(cookie []byte) (*AlacDecoder, error) {
	if len(cookie) < 24 {
		return nil, fmt.Errorf("ALAC cookie 长度不足: %d", len(cookie))
	}
	frameLen := binary.BigEndian.Uint32(cookie[0:4])
	compatVer := cookie[4]
	bitDepth := cookie[5]
	pb := cookie[6]
	mb := cookie[7]
	kb := cookie[8]
	channels := int(cookie[9])
	maxRun := binary.BigEndian.Uint16(cookie[10:12])
	sampleRate := binary.BigEndian.Uint32(cookie[20:24])

	if compatVer != 0 {
		return nil, fmt.Errorf("不支持的 ALAC 版本: %d", compatVer)
	}
	if bitDepth != 16 && bitDepth != 20 && bitDepth != 24 && bitDepth != 32 {
		return nil, fmt.Errorf("不支持的 ALAC 位深: %d", bitDepth)
	}
	if channels < 1 || channels > 8 {
		return nil, fmt.Errorf("不支持的 ALAC 声道数: %d", channels)
	}
	if frameLen == 0 || frameLen > 65535 {
		return nil, fmt.Errorf("非法的 ALAC 帧长度: %d", frameLen)
	}
	if sampleRate == 0 || sampleRate > 655350 {
		return nil, fmt.Errorf("非法的 ALAC 采样率: %d", sampleRate)
	}
	if maxRun == 0 {
		maxRun = alacMaxRunDefault
	}

	chBufs := make([][]int32, channels)
	for i := 0; i < channels; i++ {
		chBufs[i] = make([]int32, frameLen)
	}

	return &AlacDecoder{
		FrameLength: frameLen,
		BitDepth:    bitDepth,
		PB:          pb,
		MB:          mb,
		KB:          kb,
		Channels:    channels,
		MaxRun:      maxRun,
		SampleRate:  sampleRate,
		predBuf:     make([]int32, frameLen),
		mixBufU:     make([]int32, frameLen),
		mixBufV:     make([]int32, frameLen),
		shiftBufU:   make([]uint16, frameLen),
		shiftBufV:   make([]uint16, frameLen),
		channelBuf:  chBufs,
	}, nil
}

type alacBitReader struct {
	buf    []byte
	bitPos int
	maxBit int
}

func newAlacBitReader(buf []byte) *alacBitReader {
	return &alacBitReader{
		buf:    buf,
		bitPos: 0,
		maxBit: len(buf) * 8,
	}
}

func (r *alacBitReader) bitsLeft() int {
	if r.bitPos >= r.maxBit {
		return 0
	}
	return r.maxBit - r.bitPos
}

func (r *alacBitReader) peek32(n int) uint32 {
	if n <= 0 {
		return 0
	}
	var val uint32
	pos := r.bitPos
	rem := n
	for rem > 0 {
		byteIdx := pos >> 3
		bitOff := pos & 7
		take := 8 - bitOff
		if take > rem {
			take = rem
		}
		var b byte
		if byteIdx < len(r.buf) {
			b = r.buf[byteIdx]
		}
		shift := uint(8 - bitOff - take)
		mask := byte((1 << uint(take)) - 1)
		val = (val << uint(take)) | uint32((b>>shift)&mask)
		pos += take
		rem -= take
	}
	return val
}

func (r *alacBitReader) read(n int) uint32 {
	v := r.peek32(n)
	r.bitPos += n
	return v
}

func (r *alacBitReader) advance(n int) {
	r.bitPos += n
}

func (r *alacBitReader) alignByte() {
	if rem := r.bitPos & 7; rem != 0 {
		r.bitPos += 8 - rem
	}
}

func (r *alacBitReader) dynGet(m, k, maxBits uint32) uint32 {
	top9 := r.peek32(alacMaxPrefix)
	inv := (^top9) & ((1 << alacMaxPrefix) - 1)
	var prefix uint32
	if inv == 0 {
		prefix = alacMaxPrefix
	} else {
		prefix = uint32(bits.LeadingZeros32(inv) - (32 - alacMaxPrefix))
	}

	if prefix < alacMaxPrefix {
		r.advance(int(prefix) + 1)
		if m <= 1 || k <= 1 {
			return prefix
		}
		extra := r.peek32(int(k))
		if extra > 1 {
			r.advance(int(k))
			return prefix*m + extra - 1
		}
		r.advance(int(k) - 1)
		return prefix * m
	}
	r.advance(alacMaxPrefix)
	return r.read(int(maxBits))
}

func alacSignExtend32(val int32, nBits uint32) int32 {
	if nBits == 0 || nBits >= 32 {
		return val
	}
	shift := 32 - nBits
	return (val << shift) >> shift
}

func alacSignOfInt(v int32) int32 {
	if v > 0 {
		return 1
	}
	if v < 0 {
		return -1
	}
	return 0
}

func alacLead32(v uint32) uint32 {
	if v == 0 {
		return 32
	}
	return uint32(bits.LeadingZeros32(v))
}

func alacLg3a(x uint32) uint32 {
	return 31 - alacLead32(x+3)
}

func alacDynDecomp(r *alacBitReader, pb, mb, kb uint32, bitSize uint32, out []int32, hitFFmpegBug *bool) error {
	numSamples := len(out)
	var zmode uint32
	c := 0

	for c < numSamples {
		if r.bitPos >= r.maxBit {
			return errors.New("ALAC 比特流截断")
		}
		m := mb >> alacQBShift
		k := alacLg3a(m)
		if k > kb {
			k = kb
		}
		mEff := (uint32(1) << k) - 1
		n := r.dynGet(mEff, k, bitSize)

		ndecode := n + zmode
		del := int32(ndecode>>1) ^ -int32(ndecode&1)
		out[c] = del
		c++

		if zmode != 0 && n == alacMaxMeanClamp && c < numSamples && hitFFmpegBug != nil {
			*hitFFmpegBug = true
		}

		if n > alacMaxMeanClamp {
			mb = alacMeanClampVal
		} else {
			mb = pb*ndecode + mb - ((pb * mb) >> alacQBShift)
		}
		zmode = 0

		if ((mb << alacMMulShift) < alacQB) && c < numSamples {
			zmode = 1
			kz := alacLead32(mb) - alacBitOff + ((mb + alacMOff) >> alacMDenShift)
			if kz > kb {
				kz = kb
			}
			mz := ((uint32(1) << kz) - 1) & 0xffff
			run := int(r.dynGet(mz, kz, 16))
			if run > numSamples-c {
				return errors.New("ALAC 零游程超出帧样本数")
			}
			for j := 0; j < run; j++ {
				out[c] = 0
				c++
			}
			if run >= 65535 {
				zmode = 0
			}
			mb = 0
		}
	}
	if r.bitPos > r.maxBit {
		return errors.New("ALAC 比特流截断")
	}
	return nil
}

func alacUnpcBlock(pc1, out []int32, coefs []int16, numActive int, chanBits, denShift uint32) {
	num := len(pc1)
	if num == 0 {
		return
	}
	out[0] = pc1[0]
	if numActive == 0 {
		if &pc1[0] != &out[0] {
			copy(out[1:], pc1[1:])
		}
		return
	}
	if numActive == 31 {
		prev := out[0]
		for j := 1; j < num; j++ {
			prev = alacSignExtend32(pc1[j]+prev, chanBits)
			out[j] = prev
		}
		return
	}

	lim := numActive + 1
	if lim > num {
		lim = num
	}
	for j := 1; j < lim; j++ {
		out[j] = alacSignExtend32(pc1[j]+out[j-1], chanBits)
	}

	var denHalf int32
	if denShift > 0 {
		denHalf = int32(1) << (denShift - 1)
	}

	for j := numActive + 1; j < num; j++ {
		top := out[j-numActive-1]
		sum1 := denHalf
		for k := 0; k < numActive; k++ {
			sum1 += (out[j-1-k] - top) * int32(coefs[k])
		}
		del := pc1[j]
		del0 := del
		sg := alacSignOfInt(del)
		del += top + (sum1 >> denShift)
		out[j] = alacSignExtend32(del, chanBits)

		if sg > 0 {
			for k := numActive - 1; k >= 0; k-- {
				dd := top - out[j-1-k]
				sgn := alacSignOfInt(dd)
				coefs[k] -= int16(sgn)
				del0 -= int32(numActive-k) * ((sgn * dd) >> denShift)
				if del0 <= 0 {
					break
				}
			}
		} else if sg < 0 {
			for k := numActive - 1; k >= 0; k-- {
				dd := top - out[j-1-k]
				sgn := alacSignOfInt(dd)
				coefs[k] += int16(sgn)
				del0 -= int32(numActive-k) * ((-sgn * dd) >> denShift)
				if del0 >= 0 {
					break
				}
			}
		}
	}
}

func alacToFlacChannelMap(channels int) []int {
	switch channels {
	case 3:
		return []int{1, 2, 0}
	case 4:
		return []int{1, 2, 0, 3}
	case 5:
		return []int{1, 2, 0, 3, 4}
	case 6:
		return []int{1, 2, 0, 5, 3, 4}
	case 7:
		return []int{1, 2, 0, 6, 3, 4, 5}
	case 8:
		return []int{1, 2, 0, 7, 5, 6, 3, 4}
	default:
		return nil
	}
}

func (d *AlacDecoder) DecodePacket(packet []byte, dst []int32) (int, error) {
	return d.decodePacket(packet, dst, false, nil)
}

func (d *AlacDecoder) DecodePacketStrict(packet []byte, dst []int32) (int, error) {
	return d.decodePacket(packet, dst, true, nil)
}

func (d *AlacDecoder) DecodePacketInspect(packet []byte) (int, bool, error) {
	var hitFFmpegBug bool
	n, err := d.decodePacket(packet, nil, true, &hitFFmpegBug)
	return n, hitFFmpegBug, err
}

func alacDynDecompValidate(r *alacBitReader, pb, mb, kb uint32, bitSize uint32, numSamples int, hitFFmpegBug *bool) error {
	var zmode uint32
	c := 0

	for c < numSamples {
		if r.bitPos >= r.maxBit {
			return errors.New("ALAC 比特流截断")
		}
		m := mb >> alacQBShift
		k := alacLg3a(m)
		if k > kb {
			k = kb
		}
		mEff := (uint32(1) << k) - 1
		n := r.dynGet(mEff, k, bitSize)

		ndecode := n + zmode
		c++

		if zmode != 0 && n == alacMaxMeanClamp && c < numSamples && hitFFmpegBug != nil {
			*hitFFmpegBug = true
		}

		if n > alacMaxMeanClamp {
			mb = alacMeanClampVal
		} else {
			mb = pb*ndecode + mb - ((pb * mb) >> alacQBShift)
		}
		zmode = 0

		if ((mb << alacMMulShift) < alacQB) && c < numSamples {
			zmode = 1
			kz := alacLead32(mb) - alacBitOff + ((mb + alacMOff) >> alacMDenShift)
			if kz > kb {
				kz = kb
			}
			mz := ((uint32(1) << kz) - 1) & 0xffff
			run := int(r.dynGet(mz, kz, 16))
			if run > numSamples-c {
				return errors.New("ALAC 零游程超出帧样本数")
			}
			c += run
			if run >= 65535 {
				zmode = 0
			}
			mb = 0
		}
	}
	if r.bitPos > r.maxBit {
		return errors.New("ALAC 比特流截断")
	}
	return nil
}

func (d *AlacDecoder) ValidatePacketStrict(packet []byte) (int, bool, error) {
	if len(packet) == 0 {
		return 0, false, errors.New("空 ALAC 帧")
	}
	r := newAlacBitReader(packet)
	chIdx := 0
	outSamples := -1
	hitFFmpegBug := false
	bd := uint32(d.BitDepth)

	for {
		if r.bitsLeft() < 3 {
			return 0, false, errors.New("ALAC 帧缺少结束标记 (ID_END)")
		}
		tag := r.read(3)
		if tag == alacTagEND {
			if r.bitsLeft() > 8 {
				return 0, false, errors.New("ALAC 帧尾部存在多余数据")
			}
			break
		}

		switch tag {
		case alacTagSCE, alacTagLFE:
			if chIdx >= d.Channels || r.bitsLeft() < 20 {
				return 0, false, errors.New("ALAC SCE 头部异常")
			}
			_ = r.read(4)
			if r.read(12) != 0 {
				return 0, false, errors.New("ALAC SCE 保留位非零")
			}
			partial := r.read(1)
			bytesShifted := r.read(2)
			escape := r.read(1)
			if bytesShifted == 3 {
				return 0, false, errors.New("ALAC bytesShifted 非法")
			}
			shift := bytesShifted * 8
			if shift >= bd {
				return 0, false, errors.New("ALAC shift 超过位深")
			}

			numSamples := int(d.FrameLength)
			if partial != 0 {
				if r.bitsLeft() < 32 {
					return 0, false, errors.New("ALAC SCE 样本数截断")
				}
				numSamples = int(r.read(32))
			}
			if numSamples <= 0 || numSamples > int(d.FrameLength) {
				return 0, false, fmt.Errorf("ALAC SCE 样本数非法: %d", numSamples)
			}
			if outSamples < 0 {
				outSamples = numSamples
			} else if outSamples != numSamples {
				return 0, false, errors.New("ALAC 多声道样本数不一致")
			}

			if escape == 0 {
				if r.bitsLeft() < 32 {
					return 0, false, errors.New("ALAC SCE 预测参数截断")
				}
				_ = r.read(24)
				pbFactorU := r.read(3)
				numU := int(r.read(5))
				if r.bitsLeft() < numU*16 {
					return 0, false, errors.New("ALAC SCE 预测系数截断")
				}
				r.advance(numU * 16)
				if bytesShifted != 0 {
					if r.bitsLeft() < numSamples*int(shift) {
						return 0, false, errors.New("ALAC SCE shift 位截断")
					}
					r.advance(numSamples * int(shift))
				}
				chanBits := bd - shift
				pbLocal := (uint32(d.PB) * pbFactorU) >> 2
				if err := alacDynDecompValidate(r, pbLocal, uint32(d.MB), uint32(d.KB), chanBits, numSamples, &hitFFmpegBug); err != nil {
					return 0, false, err
				}
			} else {
				if r.bitsLeft() < numSamples*int(bd) {
					return 0, false, errors.New("ALAC SCE 无压缩样本截断")
				}
				r.advance(numSamples * int(bd))
			}
			chIdx++

		case alacTagCPE:
			if chIdx+1 >= d.Channels || r.bitsLeft() < 20 {
				return 0, false, errors.New("ALAC CPE 头部异常")
			}
			_ = r.read(4)
			if r.read(12) != 0 {
				return 0, false, errors.New("ALAC CPE 保留位非零")
			}
			partial := r.read(1)
			bytesShifted := r.read(2)
			escape := r.read(1)
			if bytesShifted == 3 {
				return 0, false, errors.New("ALAC bytesShifted 非法")
			}
			shift := bytesShifted * 8
			if shift >= bd {
				return 0, false, errors.New("ALAC shift 超过位深")
			}

			numSamples := int(d.FrameLength)
			if partial != 0 {
				if r.bitsLeft() < 32 {
					return 0, false, errors.New("ALAC CPE 样本数截断")
				}
				numSamples = int(r.read(32))
			}
			if numSamples <= 0 || numSamples > int(d.FrameLength) {
				return 0, false, fmt.Errorf("ALAC CPE 样本数非法: %d", numSamples)
			}
			if outSamples < 0 {
				outSamples = numSamples
			} else if outSamples != numSamples {
				return 0, false, errors.New("ALAC 多声道样本数不一致")
			}

			if escape == 0 {
				if r.bitsLeft() < 32 {
					return 0, false, errors.New("ALAC CPE 预测参数截断")
				}
				_ = r.read(24)
				pbFactorU := r.read(3)
				numU := int(r.read(5))
				if r.bitsLeft() < numU*16+16 {
					return 0, false, errors.New("ALAC CPE U 系数截断")
				}
				r.advance(numU * 16)
				_ = r.read(8)
				pbFactorV := r.read(3)
				numV := int(r.read(5))
				if r.bitsLeft() < numV*16 {
					return 0, false, errors.New("ALAC CPE V 系数截断")
				}
				r.advance(numV * 16)
				if bytesShifted != 0 {
					if r.bitsLeft() < numSamples*2*int(shift) {
						return 0, false, errors.New("ALAC CPE shift 位截断")
					}
					r.advance(numSamples * 2 * int(shift))
				}
				chanBits := bd - shift + 1
				if chanBits > 32 {
					chanBits = 32
				}
				pbU := (uint32(d.PB) * pbFactorU) >> 2
				if err := alacDynDecompValidate(r, pbU, uint32(d.MB), uint32(d.KB), chanBits, numSamples, &hitFFmpegBug); err != nil {
					return 0, false, err
				}
				pbV := (uint32(d.PB) * pbFactorV) >> 2
				if err := alacDynDecompValidate(r, pbV, uint32(d.MB), uint32(d.KB), chanBits, numSamples, &hitFFmpegBug); err != nil {
					return 0, false, err
				}
			} else {
				if r.bitsLeft() < numSamples*2*int(bd) {
					return 0, false, errors.New("ALAC CPE 无压缩样本截断")
				}
				r.advance(numSamples * 2 * int(bd))
			}
			chIdx += 2

		case alacTagDSE:
			if r.bitsLeft() < 13 {
				return 0, false, errors.New("ALAC DSE 截断")
			}
			_ = r.read(4)
			align := r.read(1)
			cnt := int(r.read(8))
			if cnt == 255 {
				if r.bitsLeft() < 8 {
					return 0, false, errors.New("ALAC DSE 扩展长度截断")
				}
				cnt += int(r.read(8))
			}
			if align != 0 {
				r.alignByte()
			}
			if r.bitsLeft() < cnt*8 {
				return 0, false, errors.New("ALAC DSE 负载截断")
			}
			r.advance(cnt * 8)

		case alacTagFIL:
			if r.bitsLeft() < 4 {
				return 0, false, errors.New("ALAC FIL 截断")
			}
			cnt := int(r.read(4))
			if cnt == 15 {
				if r.bitsLeft() < 8 {
					return 0, false, errors.New("ALAC FIL 长度截断")
				}
				cnt += int(r.read(8)) - 1
			}
			if r.bitsLeft() < cnt*8 {
				return 0, false, errors.New("ALAC FIL 负载截断")
			}
			r.advance(cnt * 8)

		default:
			return 0, false, fmt.Errorf("不支持的 ALAC 元素标签: %d", tag)
		}
	}

	if chIdx != d.Channels || outSamples <= 0 {
		return 0, false, fmt.Errorf("ALAC 校验声道不完整: got %d want %d", chIdx, d.Channels)
	}
	return outSamples, hitFFmpegBug, nil
}

func (d *AlacDecoder) decodePacket(packet []byte, dst []int32, strict bool, hitFFmpegBug *bool) (int, error) {
	if len(packet) == 0 {
		return 0, errors.New("空 ALAC 帧")
	}
	r := newAlacBitReader(packet)
	chIdx := 0
	outSamples := -1
	bd := uint32(d.BitDepth)

	for {
		if r.bitsLeft() < 3 {
			return 0, errors.New("ALAC 帧缺少结束标记 (ID_END)")
		}
		tag := r.read(3)
		if tag == alacTagEND {
			if strict && r.bitsLeft() > 8 {
				return 0, errors.New("ALAC 帧尾部存在多余数据")
			}
			break
		}

		switch tag {
		case alacTagSCE, alacTagLFE:
			if chIdx >= d.Channels {
				return 0, errors.New("ALAC 帧声道数超出配置")
			}
			if r.bitsLeft() < 20 {
				return 0, errors.New("ALAC SCE 头部截断")
			}
			_ = r.read(4)
			if r.read(12) != 0 {
				return 0, errors.New("ALAC SCE 保留位非零")
			}
			partial := r.read(1)
			bytesShifted := r.read(2)
			escape := r.read(1)
			if bytesShifted == 3 {
				return 0, errors.New("ALAC bytesShifted 非法")
			}
			shift := bytesShifted * 8
			if shift >= bd {
				return 0, errors.New("ALAC shift 超过位深")
			}

			numSamples := int(d.FrameLength)
			if partial != 0 {
				if r.bitsLeft() < 32 {
					return 0, errors.New("ALAC SCE 样本数截断")
				}
				numSamples = int(r.read(32))
			}
			if numSamples <= 0 || numSamples > int(d.FrameLength) {
				return 0, fmt.Errorf("ALAC SCE 样本数非法: %d", numSamples)
			}
			if outSamples < 0 {
				outSamples = numSamples
			} else if outSamples != numSamples {
				return 0, errors.New("ALAC 多声道样本数不一致")
			}

			chOut := d.channelBuf[chIdx][:numSamples]
			if escape == 0 {
				if r.bitsLeft() < 32 {
					return 0, errors.New("ALAC SCE 预测参数截断")
				}
				_ = r.read(8)
				_ = r.read(8)
				modeU := r.read(4)
				denShiftU := r.read(4)
				pbFactorU := r.read(3)
				numU := int(r.read(5))

				var coefsU [32]int16
				if r.bitsLeft() < numU*16 {
					return 0, errors.New("ALAC SCE 预测系数截断")
				}
				for i := 0; i < numU; i++ {
					coefsU[i] = int16(r.read(16))
				}

				if bytesShifted != 0 {
					if r.bitsLeft() < numSamples*int(shift) {
						return 0, errors.New("ALAC SCE shift 位截断")
					}
					for i := 0; i < numSamples; i++ {
						d.shiftBufU[i] = uint16(r.read(int(shift)))
					}
				}

				chanBits := bd - shift
				pbLocal := (uint32(d.PB) * pbFactorU) >> 2
				pred := d.predBuf[:numSamples]
				mixU := d.mixBufU[:numSamples]

				if err := alacDynDecomp(r, pbLocal, uint32(d.MB), uint32(d.KB), chanBits, pred, hitFFmpegBug); err != nil {
					return 0, err
				}
				if modeU == 0 {
					alacUnpcBlock(pred, mixU, coefsU[:numU], numU, chanBits, denShiftU)
				} else {
					alacUnpcBlock(pred, pred, nil, 31, chanBits, 0)
					alacUnpcBlock(pred, mixU, coefsU[:numU], numU, chanBits, denShiftU)
				}

				if bytesShifted != 0 {
					for i := 0; i < numSamples; i++ {
						v := int32((uint32(mixU[i]) << shift) | uint32(d.shiftBufU[i]))
						chOut[i] = alacSignExtend32(v, bd)
					}
				} else {
					for i := 0; i < numSamples; i++ {
						chOut[i] = alacSignExtend32(mixU[i], bd)
					}
				}
			} else {
				if r.bitsLeft() < numSamples*int(bd) {
					return 0, errors.New("ALAC SCE 无压缩样本截断")
				}
				for i := 0; i < numSamples; i++ {
					chOut[i] = alacSignExtend32(int32(r.read(int(bd))), bd)
				}
			}
			chIdx++

		case alacTagCPE:
			if chIdx+1 >= d.Channels {
				return 0, errors.New("ALAC CPE 声道数超出配置")
			}
			if r.bitsLeft() < 20 {
				return 0, errors.New("ALAC CPE 头部截断")
			}
			_ = r.read(4)
			if r.read(12) != 0 {
				return 0, errors.New("ALAC CPE 保留位非零")
			}
			partial := r.read(1)
			bytesShifted := r.read(2)
			escape := r.read(1)
			if bytesShifted == 3 {
				return 0, errors.New("ALAC bytesShifted 非法")
			}
			shift := bytesShifted * 8
			if shift >= bd {
				return 0, errors.New("ALAC shift 超过位深")
			}

			numSamples := int(d.FrameLength)
			if partial != 0 {
				if r.bitsLeft() < 32 {
					return 0, errors.New("ALAC CPE 样本数截断")
				}
				numSamples = int(r.read(32))
			}
			if numSamples <= 0 || numSamples > int(d.FrameLength) {
				return 0, fmt.Errorf("ALAC CPE 样本数非法: %d", numSamples)
			}
			if outSamples < 0 {
				outSamples = numSamples
			} else if outSamples != numSamples {
				return 0, errors.New("ALAC 多声道样本数不一致")
			}

			chL := d.channelBuf[chIdx][:numSamples]
			chR := d.channelBuf[chIdx+1][:numSamples]

			if escape == 0 {
				if r.bitsLeft() < 32 {
					return 0, errors.New("ALAC CPE 预测参数截断")
				}
				mixBits := r.read(8)
				mixRes := int32(r.read(8))

				modeU := r.read(4)
				denShiftU := r.read(4)
				pbFactorU := r.read(3)
				numU := int(r.read(5))
				var coefsU [32]int16
				if r.bitsLeft() < numU*16+16 {
					return 0, errors.New("ALAC CPE U 系数截断")
				}
				for i := 0; i < numU; i++ {
					coefsU[i] = int16(r.read(16))
				}

				modeV := r.read(4)
				denShiftV := r.read(4)
				pbFactorV := r.read(3)
				numV := int(r.read(5))
				var coefsV [32]int16
				if r.bitsLeft() < numV*16 {
					return 0, errors.New("ALAC CPE V 系数截断")
				}
				for i := 0; i < numV; i++ {
					coefsV[i] = int16(r.read(16))
				}

				if bytesShifted != 0 {
					if r.bitsLeft() < numSamples*2*int(shift) {
						return 0, errors.New("ALAC CPE shift 位截断")
					}
					for i := 0; i < numSamples; i++ {
						d.shiftBufU[i] = uint16(r.read(int(shift)))
						d.shiftBufV[i] = uint16(r.read(int(shift)))
					}
				}

				chanBits := bd - shift + 1
				if chanBits > 32 {
					chanBits = 32
				}
				pred := d.predBuf[:numSamples]
				mixU := d.mixBufU[:numSamples]
				mixV := d.mixBufV[:numSamples]

				pbU := (uint32(d.PB) * pbFactorU) >> 2
				if err := alacDynDecomp(r, pbU, uint32(d.MB), uint32(d.KB), chanBits, pred, hitFFmpegBug); err != nil {
					return 0, err
				}
				if modeU == 0 {
					alacUnpcBlock(pred, mixU, coefsU[:numU], numU, chanBits, denShiftU)
				} else {
					alacUnpcBlock(pred, pred, nil, 31, chanBits, 0)
					alacUnpcBlock(pred, mixU, coefsU[:numU], numU, chanBits, denShiftU)
				}

				pbV := (uint32(d.PB) * pbFactorV) >> 2
				if err := alacDynDecomp(r, pbV, uint32(d.MB), uint32(d.KB), chanBits, pred, hitFFmpegBug); err != nil {
					return 0, err
				}
				if modeV == 0 {
					alacUnpcBlock(pred, mixV, coefsV[:numV], numV, chanBits, denShiftV)
				} else {
					alacUnpcBlock(pred, pred, nil, 31, chanBits, 0)
					alacUnpcBlock(pred, mixV, coefsV[:numV], numV, chanBits, denShiftV)
				}

				if mixRes != 0 {
					for i := 0; i < numSamples; i++ {
						u := mixU[i]
						v := mixV[i]
						l := u + v - ((mixRes * v) >> mixBits)
						rr := l - v
						if bytesShifted != 0 {
							l = int32((uint32(l) << shift) | uint32(d.shiftBufU[i]))
							rr = int32((uint32(rr) << shift) | uint32(d.shiftBufV[i]))
						}
						chL[i] = alacSignExtend32(l, bd)
						chR[i] = alacSignExtend32(rr, bd)
					}
				} else {
					for i := 0; i < numSamples; i++ {
						l := mixU[i]
						rr := mixV[i]
						if bytesShifted != 0 {
							l = int32((uint32(l) << shift) | uint32(d.shiftBufU[i]))
							rr = int32((uint32(rr) << shift) | uint32(d.shiftBufV[i]))
						}
						chL[i] = alacSignExtend32(l, bd)
						chR[i] = alacSignExtend32(rr, bd)
					}
				}
			} else {
				if r.bitsLeft() < numSamples*2*int(bd) {
					return 0, errors.New("ALAC CPE 无压缩样本截断")
				}
				for i := 0; i < numSamples; i++ {
					chL[i] = alacSignExtend32(int32(r.read(int(bd))), bd)
					chR[i] = alacSignExtend32(int32(r.read(int(bd))), bd)
				}
			}
			chIdx += 2

		case alacTagDSE:
			if r.bitsLeft() < 13 {
				return 0, errors.New("ALAC DSE 截断")
			}
			_ = r.read(4)
			align := r.read(1)
			cnt := int(r.read(8))
			if cnt == 255 {
				cnt += int(r.read(8))
			}
			if align != 0 {
				r.alignByte()
			}
			if r.bitsLeft() < cnt*8 {
				return 0, errors.New("ALAC DSE 负载截断")
			}
			r.advance(cnt * 8)

		case alacTagFIL:
			if r.bitsLeft() < 4 {
				return 0, errors.New("ALAC FIL 截断")
			}
			cnt := int(r.read(4))
			if cnt == 15 {
				if r.bitsLeft() < 8 {
					return 0, errors.New("ALAC FIL 长度截断")
				}
				cnt += int(r.read(8)) - 1
			}
			if r.bitsLeft() < cnt*8 {
				return 0, errors.New("ALAC FIL 负载截断")
			}
			r.advance(cnt * 8)

		default:
			return 0, fmt.Errorf("不支持的 ALAC 元素标签: %d", tag)
		}
	}

	if chIdx != d.Channels || outSamples <= 0 {
		return 0, fmt.Errorf("ALAC 解码声道不完整: got %d want %d", chIdx, d.Channels)
	}
	if dst == nil {
		return outSamples, nil
	}
	need := outSamples * d.Channels
	if len(dst) < need {
		return 0, errors.New("ALAC 输出缓冲区不足")
	}

	chMap := alacToFlacChannelMap(d.Channels)
	if chMap == nil {
		for i := 0; i < outSamples; i++ {
			base := i * d.Channels
			for c := 0; c < d.Channels; c++ {
				dst[base+c] = d.channelBuf[c][i]
			}
		}
	} else {
		for i := 0; i < outSamples; i++ {
			base := i * d.Channels
			for c := 0; c < d.Channels; c++ {
				dst[base+c] = d.channelBuf[chMap[c]][i]
			}
		}
	}
	return outSamples, nil
}

func alacDynDecompTolerant(r *alacBitReader, pb, mb, kb uint32, bitSize uint32, out []int32) bool {
	numSamples := len(out)
	var zmode uint32
	c := 0

	for c < numSamples {
		if r.bitPos >= r.maxBit {
			for j := c; j < numSamples; j++ {
				out[j] = 0
			}
			return false
		}
		m := mb >> alacQBShift
		k := alacLg3a(m)
		if k > kb {
			k = kb
		}
		mEff := (uint32(1) << k) - 1
		n := r.dynGet(mEff, k, bitSize)

		ndecode := n + zmode
		del := int32(ndecode>>1) ^ -int32(ndecode&1)
		out[c] = del
		c++

		if n > alacMaxMeanClamp {
			mb = alacMeanClampVal
		} else {
			mb = pb*ndecode + mb - ((pb * mb) >> alacQBShift)
		}
		zmode = 0

		if ((mb << alacMMulShift) < alacQB) && c < numSamples {
			zmode = 1
			kz := alacLead32(mb) - alacBitOff + ((mb + alacMOff) >> alacMDenShift)
			if kz > kb {
				kz = kb
			}
			mz := ((uint32(1) << kz) - 1) & 0xffff
			run := int(r.dynGet(mz, kz, 16))
			if run > numSamples-c {
				for j := c; j < numSamples; j++ {
					out[j] = 0
				}
				return false
			}
			for j := 0; j < run; j++ {
				out[c] = 0
				c++
			}
			if run >= 65535 {
				zmode = 0
			}
			mb = 0
		}
	}
	return r.bitPos <= r.maxBit
}

func (d *AlacDecoder) DecodePacketTolerant(packet []byte, expectedSamples int) int {
	if expectedSamples <= 0 || expectedSamples > int(d.FrameLength) {
		expectedSamples = int(d.FrameLength)
	}
	for c := 0; c < d.Channels; c++ {
		buf := d.channelBuf[c][:expectedSamples]
		for i := range buf {
			buf[i] = 0
		}
	}
	if len(packet) == 0 {
		return expectedSamples
	}

	r := newAlacBitReader(packet)
	chIdx := 0
	outSamples := -1
	bd := uint32(d.BitDepth)

	for chIdx < d.Channels {
		if r.bitsLeft() < 3 {
			break
		}
		tag := r.read(3)
		if tag == alacTagEND {
			break
		}

		switch tag {
		case alacTagSCE, alacTagLFE:
			if r.bitsLeft() < 20 {
				chIdx = d.Channels
				break
			}
			_ = r.read(4)
			if r.read(12) != 0 {
				chIdx = d.Channels
				break
			}
			partial := r.read(1)
			bytesShifted := r.read(2)
			escape := r.read(1)
			if bytesShifted == 3 || bytesShifted*8 >= bd {
				chIdx = d.Channels
				break
			}
			shift := bytesShifted * 8
			numSamples := int(d.FrameLength)
			if partial != 0 {
				if r.bitsLeft() < 32 {
					chIdx = d.Channels
					break
				}
				numSamples = int(r.read(32))
			}
			if numSamples <= 0 || numSamples > int(d.FrameLength) {
				chIdx = d.Channels
				break
			}
			if outSamples < 0 {
				outSamples = numSamples
			} else if outSamples != numSamples {
				chIdx = d.Channels
				break
			}

			chOut := d.channelBuf[chIdx][:numSamples]
			if escape == 0 {
				if r.bitsLeft() < 32 {
					chIdx = d.Channels
					break
				}
				_ = r.read(8)
				_ = r.read(8)
				modeU := r.read(4)
				denShiftU := r.read(4)
				pbFactorU := r.read(3)
				numU := int(r.read(5))
				var coefsU [32]int16
				if r.bitsLeft() < numU*16 {
					chIdx = d.Channels
					break
				}
				for i := 0; i < numU; i++ {
					coefsU[i] = int16(r.read(16))
				}
				if bytesShifted != 0 {
					if r.bitsLeft() < numSamples*int(shift) {
						chIdx = d.Channels
						break
					}
					for i := 0; i < numSamples; i++ {
						d.shiftBufU[i] = uint16(r.read(int(shift)))
					}
				}
				chanBits := bd - shift
				pbLocal := (uint32(d.PB) * pbFactorU) >> 2
				pred := d.predBuf[:numSamples]
				mixU := d.mixBufU[:numSamples]
				_ = alacDynDecompTolerant(r, pbLocal, uint32(d.MB), uint32(d.KB), chanBits, pred)
				if modeU == 0 {
					alacUnpcBlock(pred, mixU, coefsU[:numU], numU, chanBits, denShiftU)
				} else {
					alacUnpcBlock(pred, pred, nil, 31, chanBits, 0)
					alacUnpcBlock(pred, mixU, coefsU[:numU], numU, chanBits, denShiftU)
				}
				if bytesShifted != 0 {
					for i := 0; i < numSamples; i++ {
						v := int32((uint32(mixU[i]) << shift) | uint32(d.shiftBufU[i]))
						chOut[i] = alacSignExtend32(v, bd)
					}
				} else {
					for i := 0; i < numSamples; i++ {
						chOut[i] = alacSignExtend32(mixU[i], bd)
					}
				}
			} else {
				for i := 0; i < numSamples; i++ {
					if r.bitsLeft() < int(bd) {
						chOut[i] = 0
						continue
					}
					chOut[i] = alacSignExtend32(int32(r.read(int(bd))), bd)
				}
			}
			chIdx++

		case alacTagCPE:
			if chIdx+1 >= d.Channels || r.bitsLeft() < 20 {
				chIdx = d.Channels
				break
			}
			_ = r.read(4)
			if r.read(12) != 0 {
				chIdx = d.Channels
				break
			}
			partial := r.read(1)
			bytesShifted := r.read(2)
			escape := r.read(1)
			if bytesShifted == 3 || bytesShifted*8 >= bd {
				chIdx = d.Channels
				break
			}
			shift := bytesShifted * 8
			numSamples := int(d.FrameLength)
			if partial != 0 {
				if r.bitsLeft() < 32 {
					chIdx = d.Channels
					break
				}
				numSamples = int(r.read(32))
			}
			if numSamples <= 0 || numSamples > int(d.FrameLength) {
				chIdx = d.Channels
				break
			}
			if outSamples < 0 {
				outSamples = numSamples
			} else if outSamples != numSamples {
				chIdx = d.Channels
				break
			}

			chL := d.channelBuf[chIdx][:numSamples]
			chR := d.channelBuf[chIdx+1][:numSamples]
			if escape == 0 {
				if r.bitsLeft() < 32 {
					chIdx = d.Channels
					break
				}
				mixBits := r.read(8)
				mixRes := int32(r.read(8))

				modeU := r.read(4)
				denShiftU := r.read(4)
				pbFactorU := r.read(3)
				numU := int(r.read(5))
				var coefsU [32]int16
				if r.bitsLeft() < numU*16+16 {
					chIdx = d.Channels
					break
				}
				for i := 0; i < numU; i++ {
					coefsU[i] = int16(r.read(16))
				}

				modeV := r.read(4)
				denShiftV := r.read(4)
				pbFactorV := r.read(3)
				numV := int(r.read(5))
				var coefsV [32]int16
				if r.bitsLeft() < numV*16 {
					chIdx = d.Channels
					break
				}
				for i := 0; i < numV; i++ {
					coefsV[i] = int16(r.read(16))
				}

				if bytesShifted != 0 {
					if r.bitsLeft() < numSamples*2*int(shift) {
						chIdx = d.Channels
						break
					}
					for i := 0; i < numSamples; i++ {
						d.shiftBufU[i] = uint16(r.read(int(shift)))
						d.shiftBufV[i] = uint16(r.read(int(shift)))
					}
				}

				chanBits := bd - shift + 1
				if chanBits > 32 {
					chanBits = 32
				}
				pred := d.predBuf[:numSamples]
				mixU := d.mixBufU[:numSamples]
				mixV := d.mixBufV[:numSamples]

				pbU := (uint32(d.PB) * pbFactorU) >> 2
				okU := alacDynDecompTolerant(r, pbU, uint32(d.MB), uint32(d.KB), chanBits, pred)
				if modeU == 0 {
					alacUnpcBlock(pred, mixU, coefsU[:numU], numU, chanBits, denShiftU)
				} else {
					alacUnpcBlock(pred, pred, nil, 31, chanBits, 0)
					alacUnpcBlock(pred, mixU, coefsU[:numU], numU, chanBits, denShiftU)
				}

				if okU {
					pbV := (uint32(d.PB) * pbFactorV) >> 2
					_ = alacDynDecompTolerant(r, pbV, uint32(d.MB), uint32(d.KB), chanBits, pred)
					if modeV == 0 {
						alacUnpcBlock(pred, mixV, coefsV[:numV], numV, chanBits, denShiftV)
					} else {
						alacUnpcBlock(pred, pred, nil, 31, chanBits, 0)
						alacUnpcBlock(pred, mixV, coefsV[:numV], numV, chanBits, denShiftV)
					}
				} else {
					for i := 0; i < numSamples; i++ {
						mixV[i] = 0
					}
				}

				if mixRes != 0 {
					for i := 0; i < numSamples; i++ {
						u := mixU[i]
						v := mixV[i]
						l := u + v - ((mixRes * v) >> mixBits)
						rr := l - v
						if bytesShifted != 0 {
							l = int32((uint32(l) << shift) | uint32(d.shiftBufU[i]))
							rr = int32((uint32(rr) << shift) | uint32(d.shiftBufV[i]))
						}
						chL[i] = alacSignExtend32(l, bd)
						chR[i] = alacSignExtend32(rr, bd)
					}
				} else {
					for i := 0; i < numSamples; i++ {
						l := mixU[i]
						rr := mixV[i]
						if bytesShifted != 0 {
							l = int32((uint32(l) << shift) | uint32(d.shiftBufU[i]))
							rr = int32((uint32(rr) << shift) | uint32(d.shiftBufV[i]))
						}
						chL[i] = alacSignExtend32(l, bd)
						chR[i] = alacSignExtend32(rr, bd)
					}
				}
			} else {
				for i := 0; i < numSamples; i++ {
					if r.bitsLeft() < 2*int(bd) {
						chL[i] = 0
						chR[i] = 0
						continue
					}
					chL[i] = alacSignExtend32(int32(r.read(int(bd))), bd)
					chR[i] = alacSignExtend32(int32(r.read(int(bd))), bd)
				}
			}
			chIdx += 2

		case alacTagDSE:
			if r.bitsLeft() < 13 {
				chIdx = d.Channels
				break
			}
			_ = r.read(4)
			align := r.read(1)
			cnt := int(r.read(8))
			if cnt == 255 {
				if r.bitsLeft() < 8 {
					chIdx = d.Channels
					break
				}
				cnt += int(r.read(8))
			}
			if align != 0 {
				r.alignByte()
			}
			if r.bitsLeft() < cnt*8 {
				chIdx = d.Channels
				break
			}
			r.advance(cnt * 8)

		case alacTagFIL:
			if r.bitsLeft() < 4 {
				chIdx = d.Channels
				break
			}
			cnt := int(r.read(4))
			if cnt == 15 {
				if r.bitsLeft() < 8 {
					chIdx = d.Channels
					break
				}
				cnt += int(r.read(8)) - 1
			}
			if r.bitsLeft() < cnt*8 {
				chIdx = d.Channels
				break
			}
			r.advance(cnt * 8)

		default:
			chIdx = d.Channels
		}
	}

	if outSamples <= 0 {
		return expectedSamples
	}
	return outSamples
}

type alacBitWriter struct {
	buf    []byte
	cur    byte
	bitCnt int
}

func (w *alacBitWriter) write(val uint32, n int) {
	for i := n - 1; i >= 0; i-- {
		w.cur = (w.cur << 1) | byte((val>>uint(i))&1)
		w.bitCnt++
		if w.bitCnt == 8 {
			w.buf = append(w.buf, w.cur)
			w.cur = 0
			w.bitCnt = 0
		}
	}
}

func (w *alacBitWriter) finish() []byte {
	if w.bitCnt > 0 {
		w.cur <<= uint(8 - w.bitCnt)
		w.buf = append(w.buf, w.cur)
		w.cur = 0
		w.bitCnt = 0
	}
	return w.buf
}

var alacChannelElemTags = [9][]uint32{
	nil,
	{alacTagSCE},
	{alacTagCPE},
	{alacTagSCE, alacTagCPE},
	{alacTagSCE, alacTagCPE, alacTagSCE},
	{alacTagSCE, alacTagCPE, alacTagCPE},
	{alacTagSCE, alacTagCPE, alacTagCPE, alacTagLFE},
	{alacTagSCE, alacTagCPE, alacTagCPE, alacTagSCE, alacTagLFE},
	{alacTagSCE, alacTagCPE, alacTagCPE, alacTagCPE, alacTagLFE},
}

func EncodeAlacEscapePacket(cfg *AlacConfig, channels [][]int32, numSamples int) []byte {
	if cfg == nil || cfg.Channels < 1 || cfg.Channels > 8 || numSamples <= 0 || numSamples > int(cfg.MaxBlock) {
		return nil
	}
	if len(channels) < cfg.Channels {
		return nil
	}
	elems := alacChannelElemTags[cfg.Channels]
	bd := int(cfg.BitDepth)
	partial := uint32(0)
	if uint32(numSamples) != cfg.MaxBlock {
		partial = 1
	}

	estBits := len(elems)*(23+int(partial)*32) + numSamples*cfg.Channels*bd + 3
	w := alacBitWriter{buf: make([]byte, 0, (estBits+7)/8)}
	var instCount [8]uint32
	chIdx := 0

	for _, tag := range elems {
		inst := instCount[tag]
		instCount[tag]++
		w.write(tag, 3)
		w.write(inst, 4)
		w.write(0, 12)
		w.write(partial, 1)
		w.write(0, 2)
		w.write(1, 1)
		if partial != 0 {
			w.write(uint32(numSamples), 32)
		}
		if tag == alacTagCPE {
			chL := channels[chIdx]
			chR := channels[chIdx+1]
			for i := 0; i < numSamples; i++ {
				w.write(uint32(chL[i]), bd)
				w.write(uint32(chR[i]), bd)
			}
			chIdx += 2
		} else {
			ch := channels[chIdx]
			for i := 0; i < numSamples; i++ {
				w.write(uint32(ch[i]), bd)
			}
			chIdx++
		}
	}
	w.write(alacTagEND, 3)
	return w.finish()
}