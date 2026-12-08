package mvmedia

import (
	"crypto/aes"
	"crypto/cipher"
	"encoding/base64"
	"errors"
	"strings"
)

type AES128 struct {
	block cipher.Block
}

func NewAES128(key [16]byte) *AES128 {
	b, err := aes.NewCipher(key[:])
	if err != nil {
		panic(err)
	}
	return &AES128{block: b}
}

func (a *AES128) EncryptBlock(block *[16]byte) {
	a.block.Encrypt(block[:], block[:])
}

func (a *AES128) DecryptBlock(block *[16]byte) {
	a.block.Decrypt(block[:], block[:])
}

func (a *AES128) CBCDecrypt(data []byte, prev *[16]byte) {
	n := len(data) &^ 15
	var saved [16]byte
	for off := 0; off < n; off += 16 {
		blk := data[off : off+16]
		copy(saved[:], blk)
		a.block.Decrypt(blk, blk)
		for i := 0; i < 16; i++ {
			blk[i] ^= prev[i]
		}
		*prev = saved
	}
}

func (a *AES128) CBCEncrypt(data []byte, iv [16]byte) {
	n := len(data) &^ 15
	prev := iv
	for off := 0; off < n; off += 16 {
		blk := data[off : off+16]
		for i := 0; i < 16; i++ {
			blk[i] ^= prev[i]
		}
		a.block.Encrypt(blk, blk)
		copy(prev[:], blk)
	}
}

func (a *AES128) ECBEncrypt(data []byte) {
	n := len(data) &^ 15
	for off := 0; off < n; off += 16 {
		blk := data[off : off+16]
		a.block.Encrypt(blk, blk)
	}
}

func cmacDouble(in [16]byte) [16]byte {
	var out [16]byte
	var carry byte
	for i := 15; i >= 0; i-- {
		out[i] = (in[i] << 1) | carry
		carry = in[i] >> 7
	}
	if (in[0] & 0x80) != 0 {
		out[15] ^= 0x87
	}
	return out
}

func AESCMAC(key [16]byte, message []byte) [16]byte {
	c := NewAES128(key)
	var l [16]byte
	c.EncryptBlock(&l)
	k1 := cmacDouble(l)
	k2 := cmacDouble(k1)

	complete := len(message) > 0 && len(message)%16 == 0
	blocks := 1
	if len(message) > 0 {
		blocks = (len(message) + 15) / 16
	}

	var state [16]byte
	for i := 0; i < blocks; i++ {
		var blk [16]byte
		start := i * 16
		if start > len(message) {
			start = len(message)
		}
		end := (i + 1) * 16
		if end > len(message) {
			end = len(message)
		}
		part := message[start:end]
		copy(blk[:], part)
		if i == blocks-1 {
			if complete {
				for j := 0; j < 16; j++ {
					blk[j] ^= k1[j]
				}
			} else {
				blk[len(part)] = 0x80
				for j := 0; j < 16; j++ {
					blk[j] ^= k2[j]
				}
			}
		}
		for j := 0; j < 16; j++ {
			state[j] ^= blk[j]
		}
		c.EncryptBlock(&state)
	}
	return state
}

func Base64Encode(data []byte) string {
	return base64.StdEncoding.EncodeToString(data)
}

func Base64DecodeStrict(text string) ([]byte, error) {
	cleaned := strings.ReplaceAll(strings.ReplaceAll(strings.TrimSpace(text), "\r", ""), "\n", "")
	if len(cleaned)%4 != 0 {
		return nil, errors.New("illegal base64 length")
	}
	return base64.StdEncoding.DecodeString(cleaned)
}