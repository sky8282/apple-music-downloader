package mvmedia

import (
	"bytes"
	"crypto"
	"crypto/rand"
	"crypto/rsa"
	"crypto/sha1"
	"crypto/x509"
	"encoding/binary"
	"errors"
	"fmt"
	"math"
	"sync"
)

var WidevineSystemID = [16]byte{
	0xed, 0xef, 0x8b, 0xa9, 0x79, 0xd6, 0x4a, 0xce,
	0xa3, 0xc8, 0x27, 0xdc, 0xd5, 0x1d, 0x21, 0xed,
}

const defaultWidevineDeviceB64 = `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
J3n9gc+cjBKGqz2AgcsFCigSZ5vpLtz/wEk5PxIGKJ6OWjEy4D5HZG0p2MYyhM84fUh3TOfuexK1
ceWrOfPxCbxSPRi9w0BEaDmixt/K4mIalUFTBJsWxtE6ww38UmFLktWoMM8+QLnhxe6jmuVpuchd
LtnMPnkAs6XjGrQFCq4CCAESEGnj6Ji7LD+4o7MoHYT4jBQYjtW+kQUijgIwggEKAoIBAQDY9um1
ifBRIOmkPtDZTqH+CZUBbb0eK0Cn3NHFf8MFUDzPEz+emK/OTub/hNxCJCao//pP5L8tRNUPFDrr
vCBMo7Rn+iUb+mA/2yXiJ6ivqcN9Cu9i5qOU1ygon9SWZRsujFFB8nxVreY5Lzeq0283zn1Cg1st
cX4tOHT7utPzFG/ReDFQt0O/GLlzVwB0d1sn3SKMO4XLjhZdncrtF9jljpg7xjMIlnWJUqxDo7TQ
kTytJmUl0kcM7bndBLerAdJFGaXc6oSY4eNy/IGDluLCQR3KZEQsy/mLeV1ggQ44MFr7XOM+rd+4
/314q/deQbjHqjWFuVr8iIaKbq+R63ShAgMBAAEo8CISgAMii2Mw6z+Qs1bvvxGStie9tpcgoO2u
At5Zvv0CDXvrFlwnSbo+qR71Ru2IlZWVSbN5XYSIDwcwBzHjY8rNr3fgsXtSJty425djNQtF5+J2
jrAhf3Q2m7EI5aohZGpD2E0cr+dVj9o8x0uJR2NWR8FVoVQSXZpad3M/4QzBLNto/tz+UKyZwa7S
c/eTQc2+ZcDS3ZEO3lGRsH864Kf/cEGvJRBBqcpJXKfG+ItqEW1AAPptjuggzmZEzRq5xTGf6or+
bXrKjCpBS9G1SOyvCNF1k5z6lG8KsXhgQxL6ADHMoulxvUIihyPY5MpimdXfUdEQ5HA2EqNiNVNI
O4qP007jW51yAeThOry4J22xs8RdkIClOGAauLIl0lLA4flMzW+VfQl5xYxP0E5tuhn0h+844Dsl
U8ZF7U1dU2QprIApffXD9wgAACk26Rggy8e96z8i86/+YYyZQkc9hIdCAERrgEYCEbByzONrdRDs
1MrS/ch1moV5pJv63BIKvQHGvLkaFgoMY29tcGFueV9uYW1lEgZHb29nbGUaIQoKbW9kZWxfbmFt
ZRITQU9TUCBvbiBJQSBFbXVsYXRvchoYChFhcmNoaXRlY3R1cmVfbmFtZRIDeDg2Gh4KC2Rldmlj
ZV9uYW1lEg9nZW5lcmljX3g4Nl9hcm0aIgoMcHJvZHVjdF9uYW1lEhJzZGtfZ3Bob25lX3g4Nl9h
cm0aZAoKYnVpbGRfaW5mbxJWZ29vZ2xlL3Nka19ncGhvbmVfeDg2X2FybS9nZW5lcmljX3g4Nl9h
cm06OS9QU1IxLjE4MDcyMC4xMjIvNjczNjc0Mjp1c2VyZGVidWcvZGV2LWtleXMaHgoUd2lkZXZp
bmVfY2RtX3ZlcnNpb24SBjE0LjAuMBokCh9vZW1fY3J5cHRvX3NlY3VyaXR5X3BhdGNoX2xldmVs
EgEwMg4QASAAKA0wAEAASABQAA==`

const (
	wvLicenseTypeDefault       uint64 = 1
	wvRequestTypeNew           uint64 = 1
	wvProtocolVersion21        uint64 = 21
	wvMessageTypeLicenseReq    uint64 = 1
	wvKeyTypeContent           uint64 = 2
	wvAlgorithmAESCTR          uint64 = 1
)

func pbAppendVarint(out []byte, v uint64) []byte {
	for v >= 0x80 {
		out = append(out, byte(v)|0x80)
		v >>= 7
	}
	return append(out, byte(v))
}

func pbAppendUint(out []byte, field uint32, v uint64) []byte {
	out = pbAppendVarint(out, uint64(field)<<3)
	return pbAppendVarint(out, v)
}

func pbAppendBytes(out []byte, field uint32, v []byte) []byte {
	out = pbAppendVarint(out, (uint64(field)<<3)|2)
	out = pbAppendVarint(out, uint64(len(v)))
	return append(out, v...)
}

type pbWireKind int

const (
	pbVarint pbWireKind = iota
	pbBytes
	pbFixed
)

type pbField struct {
	num     uint32
	kind    pbWireKind
	varint  uint64
	rawData []byte
}

func pbReadVarint(data []byte, pos *int) (uint64, error) {
	var v uint64
	for shift := uint(0); shift < 64; shift += 7 {
		if *pos >= len(data) {
			return 0, errors.New("truncated protobuf varint")
		}
		b := data[*pos]
		*pos++
		v |= uint64(b&0x7f) << shift
		if (b & 0x80) == 0 {
			return v, nil
		}
	}
	return 0, errors.New("protobuf varint is too long")
}

func pbParseFields(data []byte) ([]pbField, error) {
	var out []pbField
	pos := 0
	for pos < len(data) {
		tag, err := pbReadVarint(data, &pos)
		if err != nil {
			return nil, err
		}
		field := uint32(tag >> 3)
		switch tag & 7 {
		case 0:
			v, err := pbReadVarint(data, &pos)
			if err != nil {
				return nil, err
			}
			out = append(out, pbField{num: field, kind: pbVarint, varint: v})
		case 1:
			if len(data)-pos < 8 {
				return nil, errors.New("truncated protobuf field")
			}
			pos += 8
			out = append(out, pbField{num: field, kind: pbFixed})
		case 2:
			n64, err := pbReadVarint(data, &pos)
			if err != nil {
				return nil, err
			}
			if n64 > uint64(len(data)-pos) {
				return nil, errors.New("truncated protobuf field")
			}
			n := int(n64)
			start := pos
			pos += n
			out = append(out, pbField{num: field, kind: pbBytes, rawData: data[start:pos]})
		case 5:
			if len(data)-pos < 4 {
				return nil, errors.New("truncated protobuf field")
			}
			pos += 4
			out = append(out, pbField{num: field, kind: pbFixed})
		default:
			return nil, fmt.Errorf("unsupported protobuf wire type %d", tag&7)
		}
	}
	return out, nil
}

func pbLastBytes(fields []pbField, field uint32) ([]byte, bool) {
	for i := len(fields) - 1; i >= 0; i-- {
		if fields[i].num == field && fields[i].kind == pbBytes {
			return fields[i].rawData, true
		}
	}
	return nil, false
}

func pbLastVarint(fields []pbField, field uint32) (uint64, bool) {
	for i := len(fields) - 1; i >= 0; i-- {
		if fields[i].num == field && fields[i].kind == pbVarint {
			return fields[i].varint, true
		}
	}
	return 0, false
}

type WidevineDevice struct {
	key      *rsa.PrivateKey
	clientID []byte
}

func DefaultWidevineDevice() (*WidevineDevice, error) {
	data, err := Base64DecodeStrict(defaultWidevineDeviceB64)
	if err != nil {
		return nil, fmt.Errorf("invalid default Widevine device: %w", err)
	}
	return ParseWidevineDevice(data)
}

func ParseWidevineDevice(data []byte) (*WidevineDevice, error) {
	if len(data) < 9 || string(data[:3]) != "WVD" {
		return nil, errors.New("invalid WVD header")
	}
	if data[3] != 2 {
		return nil, fmt.Errorf("unsupported WVD version %d", data[3])
	}
	pos := 7
	nextField := func() ([]byte, error) {
		if pos+2 > len(data) {
			return nil, errors.New("truncated WVD")
		}
		n := int(binary.BigEndian.Uint16(data[pos : pos+2]))
		if pos+2+n > len(data) {
			return nil, errors.New("truncated WVD")
		}
		val := data[pos+2 : pos+2+n]
		pos += 2 + n
		return val, nil
	}
	keyDER, err := nextField()
	if err != nil {
		return nil, err
	}
	priv, err := x509.ParsePKCS1PrivateKey(keyDER)
	if err != nil {
		return nil, fmt.Errorf("invalid Widevine device private key: %w", err)
	}
	cid, err := nextField()
	if err != nil {
		return nil, err
	}
	if len(cid) == 0 {
		return nil, errors.New("empty Widevine client ID")
	}
	cidCopy := make([]byte, len(cid))
	copy(cidCopy, cid)
	return &WidevineDevice{key: priv, clientID: cidCopy}, nil
}

func WidevineCENHeaderForKID(kid []byte) []byte {
	var out []byte
	out = pbAppendUint(out, 1, wvAlgorithmAESCTR)
	out = pbAppendBytes(out, 2, kid)
	out = pbAppendBytes(out, 3, nil)
	out = pbAppendBytes(out, 4, nil)
	out = pbAppendBytes(out, 6, nil)
	return out
}

func WidevineCENHeader(payload []byte) ([]byte, error) {
	if len(payload) >= 32 && string(payload[4:8]) == "pssh" {
		if !bytes.Equal(payload[12:28], WidevineSystemID[:]) {
			return nil, errors.New("pssh box is not a Widevine pssh")
		}
		pos := 28
		if payload[8] == 1 {
			if pos+4 > len(payload) {
				return nil, errors.New("truncated Widevine pssh box")
			}
			count := int(binary.BigEndian.Uint32(payload[pos : pos+4]))
			pos += 4 + 16*count
		}
		if pos+4 > len(payload) {
			return nil, errors.New("truncated Widevine pssh box")
		}
		n := int(binary.BigEndian.Uint32(payload[pos : pos+4]))
		if pos+4+n > len(payload) {
			return nil, errors.New("truncated Widevine pssh box")
		}
		out := make([]byte, n)
		copy(out, payload[pos+4:pos+4+n])
		return out, nil
	}
	if len(payload) == 0 {
		return nil, errors.New("empty Widevine key ID")
	}
	return WidevineCENHeaderForKID(payload), nil
}

type WidevineKey struct {
	KeyID []byte
	Key   [16]byte
}

type wvSession struct {
	requestID [32]byte
	request   []byte
}

type WidevineCDM struct {
	device   *WidevineDevice
	mu       sync.Mutex
	sessions map[string]*wvSession
}

func NewWidevineCDM(device *WidevineDevice) *WidevineCDM {
	return &WidevineCDM{
		device:   device,
		sessions: make(map[string]*wvSession),
	}
}

func (c *WidevineCDM) Open() (string, error) {
	const hexChars = "ABCDEF0123456789"
	var randomBytes [16]byte
	if _, err := rand.Read(randomBytes[:]); err != nil {
		return "", err
	}
	var reqID [32]byte
	for i := range reqID {
		reqID[i] = '0'
	}
	for i := 0; i < 16; i++ {
		reqID[i] = hexChars[randomBytes[i]&15]
	}
	reqID[16] = '0'
	reqID[17] = '1'
	id := string(reqID[:])

	c.mu.Lock()
	c.sessions[id] = &wvSession{requestID: reqID}
	c.mu.Unlock()
	return id, nil
}

func (c *WidevineCDM) Close(session string) {
	c.mu.Lock()
	delete(c.sessions, session)
	c.mu.Unlock()
}

func (c *WidevineCDM) LicenseChallenge(session string, cencHeader []byte, nowUnix uint64) ([]byte, error) {
	c.mu.Lock()
	sess, ok := c.sessions[session]
	c.mu.Unlock()
	if !ok {
		return nil, errors.New("invalid CDM session")
	}

	var cenc []byte
	cenc = pbAppendBytes(cenc, 1, cencHeader)
	cenc = pbAppendUint(cenc, 2, wvLicenseTypeDefault)
	cenc = pbAppendBytes(cenc, 3, sess.requestID[:])

	var contentID []byte
	contentID = pbAppendBytes(contentID, 1, cenc)

	var nonceBuf [4]byte
	if _, err := rand.Read(nonceBuf[:]); err != nil {
		return nil, err
	}
	nonce := binary.BigEndian.Uint32(nonceBuf[:]) % math.MaxUint32

	var msg []byte
	msg = pbAppendBytes(msg, 1, c.device.clientID)
	msg = pbAppendBytes(msg, 2, contentID)
	msg = pbAppendUint(msg, 3, wvRequestTypeNew)
	msg = pbAppendUint(msg, 4, uint64(uint32(nowUnix)))
	msg = pbAppendUint(msg, 6, wvProtocolVersion21)
	msg = pbAppendUint(msg, 7, uint64(nonce))

	digest := sha1.Sum(msg)
	sig, err := rsa.SignPSS(rand.Reader, c.device.key, crypto.SHA1, digest[:], &rsa.PSSOptions{
		SaltLength: rsa.PSSSaltLengthEqualsHash,
		Hash:       crypto.SHA1,
	})
	if err != nil {
		return nil, fmt.Errorf("RSA-PSS signing failed: %w", err)
	}

	var signed []byte
	signed = pbAppendUint(signed, 1, wvMessageTypeLicenseReq)
	signed = pbAppendBytes(signed, 2, msg)
	signed = pbAppendBytes(signed, 3, sig)

	c.mu.Lock()
	if s, exists := c.sessions[session]; exists {
		s.request = msg
	}
	c.mu.Unlock()
	return signed, nil
}

func (c *WidevineCDM) ParseLicense(session string, license []byte) ([]WidevineKey, error) {
	c.mu.Lock()
	sess, ok := c.sessions[session]
	var req []byte
	if ok {
		req = sess.request
	}
	c.mu.Unlock()
	if !ok {
		return nil, errors.New("invalid CDM session")
	}
	if len(req) == 0 {
		return nil, errors.New("no license request in this session")
	}

	signed, err := pbParseFields(license)
	if err != nil {
		return nil, fmt.Errorf("parse license response: %w", err)
	}
	encSessionKey, ok := pbLastBytes(signed, 4)
	if !ok {
		return nil, errors.New("license has no session key")
	}
	rawSessionKey, err := rsa.DecryptOAEP(sha1.New(), rand.Reader, c.device.key, encSessionKey, nil)
	if err != nil {
		return nil, fmt.Errorf("decrypt license session key: %w", err)
	}
	if len(rawSessionKey) != 16 {
		return nil, errors.New("invalid license session key")
	}
	var sessionKey [16]byte
	copy(sessionKey[:], rawSessionKey)
	aesCipher := NewAES128(wvDeriveEncryptionKey(sessionKey, req))

	msgRaw, _ := pbLastBytes(signed, 2)
	msgFields, err := pbParseFields(msgRaw)
	if err != nil {
		return nil, fmt.Errorf("parse license: %w", err)
	}

	var keys []WidevineKey
	for _, f := range msgFields {
		if f.num != 3 || f.kind != pbBytes {
			continue
		}
		container, err := pbParseFields(f.rawData)
		if err != nil {
			return nil, fmt.Errorf("parse key container: %w", err)
		}
		kt, ok := pbLastVarint(container, 4)
		if !ok || kt != wvKeyTypeContent {
			continue
		}
		ivRaw, ok := pbLastBytes(container, 2)
		if !ok || len(ivRaw) != 16 {
			return nil, errors.New("key container IV must be 16 bytes")
		}
		var iv [16]byte
		copy(iv[:], ivRaw)

		encKeyRaw, _ := pbLastBytes(container, 3)
		if len(encKeyRaw) == 0 || len(encKeyRaw)%16 != 0 {
			return nil, fmt.Errorf("key container has invalid length %d", len(encKeyRaw))
		}
		keyBuf := make([]byte, len(encKeyRaw))
		copy(keyBuf, encKeyRaw)
		aesCipher.CBCDecrypt(keyBuf, &iv)

		unpadded, err := pkcs7Unpad(keyBuf)
		if err != nil {
			return nil, err
		}
		if len(unpadded) != 16 {
			return nil, errors.New("content key is not 128 bits")
		}
		var contentKey [16]byte
		copy(contentKey[:], unpadded)
		kidRaw, _ := pbLastBytes(container, 1)
		kidCopy := make([]byte, len(kidRaw))
		copy(kidCopy, kidRaw)
		keys = append(keys, WidevineKey{KeyID: kidCopy, Key: contentKey})
	}
	return keys, nil
}

func wvDeriveEncryptionKey(sessionKey [16]byte, request []byte) [16]byte {
	ctx := make([]byte, 0, len(request)+16)
	ctx = append(ctx, 1)
	ctx = append(ctx, []byte("ENCRYPTION\x00")...)
	ctx = append(ctx, request...)
	var bits [4]byte
	binary.BigEndian.PutUint32(bits[:], 128)
	ctx = append(ctx, bits[:]...)
	return AESCMAC(sessionKey, ctx)
}

func pkcs7Unpad(data []byte) ([]byte, error) {
	if len(data) == 0 {
		return nil, errors.New("pkcs7: empty data")
	}
	n := int(data[len(data)-1])
	if n == 0 || n > 16 || n > len(data) {
		return nil, errors.New("pkcs7: invalid padding")
	}
	for _, b := range data[len(data)-n:] {
		if int(b) != n {
			return nil, errors.New("pkcs7: invalid padding")
		}
	}
	return data[:len(data)-n], nil
}