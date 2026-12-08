package mvmedia

import (
	"bytes"
	"crypto/ecdsa"
	"crypto/elliptic"
	"crypto/rand"
	"crypto/sha256"
	"encoding/binary"
	"encoding/hex"
	"errors"
	"fmt"
	"math/big"
	"net/url"
	"strconv"
	"strings"
	"sync"
	"unicode/utf16"
	"unicode/utf8"
)

const (
	playReadyClientVersion = "10.0.16384.10011"
	wmrmServerXHex         = "c8b6af16ee941aadaa5389b4af2c10e356be42af175ef3face93254e7b0b3d9b"
	wmrmServerYHex         = "982b27b5cb2341326e56aa857dbfd5c634ce2cf9ea74fca8f2af5957efeea562"
)

const defaultPlayReadyDeviceB64 = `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`

func utilToBytes(fixed []byte) []byte {
	start := 0
	for start < len(fixed) && fixed[start] == 0 {
		start++
	}
	v := make([]byte, len(fixed)-start)
	copy(v, fixed[start:])
	if len(v)%2 != 0 {
		v = append([]byte{0}, v...)
	}
	return v
}

func bigIntTo32(n *big.Int) [32]byte {
	var out [32]byte
	if n != nil {
		n.FillBytes(out[:])
	}
	return out
}

type prEccKey struct {
	d *big.Int
	x *big.Int
	y *big.Int
}

func prEccFromPrivate(data []byte) (*prEccKey, error) {
	if len(data) < 32 {
		return nil, fmt.Errorf("ECC private key must be at least 32 bytes, got %d", len(data))
	}
	curve := elliptic.P256()
	d := new(big.Int).SetBytes(data[:32])
	if d.Sign() <= 0 || d.Cmp(curve.Params().N) >= 0 {
		return nil, errors.New("ECC private key is outside the P-256 scalar range")
	}
	x, y := curve.ScalarBaseMult(data[:32])
	return &prEccKey{d: d, x: x, y: y}, nil
}

func prEccGenerate() (*prEccKey, error) {
	curve := elliptic.P256()
	n := curve.Params().N
	var buf [32]byte
	for {
		if _, err := rand.Read(buf[:]); err != nil {
			return nil, err
		}
		d := new(big.Int).SetBytes(buf[:])
		if d.Sign() > 0 && d.Cmp(n) < 0 {
			x, y := curve.ScalarBaseMult(buf[:])
			return &prEccKey{d: d, x: x, y: y}, nil
		}
	}
}

func (k *prEccKey) publicBytes() []byte {
	xb := bigIntTo32(k.x)
	yb := bigIntTo32(k.y)
	ux := utilToBytes(xb[:])
	uy := utilToBytes(yb[:])
	out := make([]byte, 0, len(ux)+len(uy))
	out = append(out, ux...)
	out = append(out, uy...)
	return out
}

func (k *prEccKey) signPrehash(digest []byte) ([]byte, error) {
	priv := &ecdsa.PrivateKey{
		PublicKey: ecdsa.PublicKey{
			Curve: elliptic.P256(),
			X:     k.x,
			Y:     k.y,
		},
		D: k.d,
	}
	r, s, err := ecdsa.Sign(rand.Reader, priv, digest)
	if err != nil {
		return nil, fmt.Errorf("ECDSA signing failed: %w", err)
	}
	sig := make([]byte, 64)
	r.FillBytes(sig[0:32])
	s.FillBytes(sig[32:64])
	return sig, nil
}

type PlayReadyDevice struct {
	encryption  *prEccKey
	signing     *prEccKey
	certificate []byte
}

func DefaultPlayReadyDevice() (*PlayReadyDevice, error) {
	data, err := Base64DecodeStrict(defaultPlayReadyDeviceB64)
	if err != nil {
		return nil, fmt.Errorf("invalid default PlayReady device: %w", err)
	}
	return ParsePlayReadyDevice(data)
}

func ParsePlayReadyDevice(data []byte) (*PlayReadyDevice, error) {
	if len(data) < 5 || string(data[:3]) != "PRD" {
		return nil, errors.New("invalid PRD header")
	}
	switch data[3] {
	case 2:
		if len(data) < 212 {
			return nil, errors.New("truncated PRD v2")
		}
		certLen := int(binary.BigEndian.Uint32(data[4:8]))
		if 8+certLen+192 > len(data) {
			return nil, errors.New("invalid PRD v2 lengths")
		}
		keysOff := 8 + certLen
		enc, err := prEccFromPrivate(data[keysOff : keysOff+96])
		if err != nil {
			return nil, err
		}
		sig, err := prEccFromPrivate(data[keysOff+96 : keysOff+192])
		if err != nil {
			return nil, err
		}
		cert := make([]byte, certLen)
		copy(cert, data[8:keysOff])
		return &PlayReadyDevice{encryption: enc, signing: sig, certificate: cert}, nil
	case 3:
		if len(data) < 297 {
			return nil, errors.New("truncated PRD v3")
		}
		if _, err := prEccFromPrivate(data[4:100]); err != nil {
			return nil, err
		}
		certLen := int(binary.BigEndian.Uint32(data[292:296]))
		if 296+certLen > len(data) {
			return nil, errors.New("invalid PRD v3 certificate length")
		}
		enc, err := prEccFromPrivate(data[100:196])
		if err != nil {
			return nil, err
		}
		sig, err := prEccFromPrivate(data[196:292])
		if err != nil {
			return nil, err
		}
		cert := make([]byte, certLen)
		copy(cert, data[296:296+certLen])
		return &PlayReadyDevice{encryption: enc, signing: sig, certificate: cert}, nil
	case 1:
		return nil, errors.New("PRD v1 devices have no encryption and signing keys")
	default:
		return nil, fmt.Errorf("unsupported PRD version %d", data[3])
	}
}

type PlayReadyKey struct {
	KeyID string
	Key   [16]byte
}

type prSession struct {
	xmlKey *prEccKey
}

type PlayReadyCDM struct {
	device   *PlayReadyDevice
	mu       sync.Mutex
	sessions map[string]*prSession
}

func NewPlayReadyCDM(device *PlayReadyDevice) *PlayReadyCDM {
	return &PlayReadyCDM{
		device:   device,
		sessions: make(map[string]*prSession),
	}
}

func (c *PlayReadyCDM) Open() (string, error) {
	var idBytes [16]byte
	if _, err := rand.Read(idBytes[:]); err != nil {
		return "", err
	}
	var xmlKey *prEccKey
	for {
		k, err := prEccGenerate()
		if err != nil {
			return "", err
		}
		xb := bigIntTo32(k.x)
		if len(utilToBytes(xb[:])) == 32 {
			xmlKey = k
			break
		}
	}
	id := hex.EncodeToString(idBytes[:])
	c.mu.Lock()
	c.sessions[id] = &prSession{xmlKey: xmlKey}
	c.mu.Unlock()
	return id, nil
}

func (c *PlayReadyCDM) Close(session string) {
	c.mu.Lock()
	delete(c.sessions, session)
	c.mu.Unlock()
}

func (c *PlayReadyCDM) LicenseChallenge(session, wrmHeader string, nowUnix uint64) (string, error) {
	c.mu.Lock()
	sess, ok := c.sessions[session]
	c.mu.Unlock()
	if !ok {
		return "", errors.New("invalid CDM session")
	}
	if wrmHeader == "" {
		return "", errors.New("empty WRM header")
	}
	ver, err := wrmHeaderVersion(wrmHeader)
	if err != nil {
		return "", err
	}
	protocol := 1
	switch ver {
	case "4.3.0.0":
		protocol = 5
	case "4.2.0.0":
		protocol = 4
	}

	srvXBytes, _ := hex.DecodeString(wmrmServerXHex)
	srvYBytes, _ := hex.DecodeString(wmrmServerYHex)
	srvX := new(big.Int).SetBytes(srvXBytes)
	srvY := new(big.Int).SetBytes(srvYBytes)

	serverData, err := ecc256Encrypt(srvX, srvY, sess.xmlKey.x, sess.xmlKey.y)
	if err != nil {
		return "", err
	}
	clientData := c.encryptedClientData(sess)

	var nonce [16]byte
	if _, err := rand.Read(nonce[:]); err != nil {
		return "", err
	}

	la := fmt.Sprintf(
		`<LA xmlns="http://schemas.microsoft.com/DRM/2007/03/protocols" Id="SignedData" xml:space="preserve">`+
			`<Version>%d</Version><ContentHeader>%s</ContentHeader>`+
			`<CLIENTINFO><CLIENTVERSION>%s</CLIENTVERSION></CLIENTINFO>`+
			`<LicenseNonce>%s</LicenseNonce><ClientTime>%d</ClientTime>`+
			`<EncryptedData xmlns="http://www.w3.org/2001/04/xmlenc#" Type="http://www.w3.org/2001/04/xmlenc#Element">`+
			`<EncryptionMethod Algorithm="http://www.w3.org/2001/04/xmlenc#aes128-cbc"></EncryptionMethod>`+
			`<KeyInfo xmlns="http://www.w3.org/2000/09/xmldsig#">`+
			`<EncryptedKey xmlns="http://www.w3.org/2001/04/xmlenc#">`+
			`<EncryptionMethod Algorithm="http://schemas.microsoft.com/DRM/2007/03/protocols#ecc256"></EncryptionMethod>`+
			`<KeyInfo xmlns="http://www.w3.org/2000/09/xmldsig#"><KeyName>WMRMServer</KeyName></KeyInfo>`+
			`<CipherData><CipherValue>%s</CipherValue></CipherData>`+
			`</EncryptedKey></KeyInfo>`+
			`<CipherData><CipherValue>%s</CipherValue></CipherData>`+
			`</EncryptedData></LA>`,
		protocol,
		wrmHeader,
		playReadyClientVersion,
		Base64Encode(nonce[:]),
		nowUnix,
		Base64Encode(serverData),
		Base64Encode(clientData),
	)

	laDigest := sha256.Sum256([]byte(la))
	signedInfo := fmt.Sprintf(
		`<SignedInfo xmlns="http://www.w3.org/2000/09/xmldsig#">`+
			`<CanonicalizationMethod Algorithm="http://www.w3.org/TR/2001/REC-xml-c14n-20010315"></CanonicalizationMethod>`+
			`<SignatureMethod Algorithm="http://schemas.microsoft.com/DRM/2007/03/protocols#ecdsa-sha256"></SignatureMethod>`+
			`<Reference URI="#SignedData"><DigestMethod Algorithm="http://schemas.microsoft.com/DRM/2007/03/protocols#sha256"></DigestMethod>`+
			`<DigestValue>%s</DigestValue></Reference></SignedInfo>`,
		Base64Encode(laDigest[:]),
	)

	siDigest := sha256.Sum256([]byte(signedInfo))
	sigBytes, err := c.device.signing.signPrehash(siDigest[:])
	if err != nil {
		return "", err
	}

	challenge := fmt.Sprintf(
		`<Challenge xmlns="http://schemas.microsoft.com/DRM/2007/03/protocols/messages">%s`+
			`<Signature xmlns="http://www.w3.org/2000/09/xmldsig#">%s<SignatureValue>%s</SignatureValue>`+
			`<KeyInfo xmlns="http://www.w3.org/2000/09/xmldsig#"><KeyValue><ECCKeyValue><PublicKey>%s</PublicKey></ECCKeyValue></KeyValue></KeyInfo></Signature></Challenge>`,
		la,
		signedInfo,
		Base64Encode(sigBytes),
		Base64Encode(c.device.signing.publicBytes()),
	)

	return fmt.Sprintf(
		`<?xml version="1.0" encoding="utf-8"?>`+
			`<soap:Envelope xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">`+
			`<soap:Body><AcquireLicense xmlns="http://schemas.microsoft.com/DRM/2007/03/protocols"><challenge>%s</challenge></AcquireLicense></soap:Body></soap:Envelope>`,
		challenge,
	), nil
}

func (c *PlayReadyCDM) encryptedClientData(sess *prSession) []byte {
	xmlStr := fmt.Sprintf(
		`<Data><CertificateChains><CertificateChain> %s </CertificateChain></CertificateChains>`+
			`<Features><Feature Name="AESCBC"></Feature><REE><AESCBC></AESCBC></REE></Features></Data>`,
		Base64Encode(c.device.certificate),
	)
	xb := bigIntTo32(sess.xmlKey.x)
	var iv, key [16]byte
	copy(iv[:], xb[:16])
	copy(key[:], xb[16:32])

	data := []byte(xmlStr)
	pad := 16 - (len(data) % 16)
	for i := 0; i < pad; i++ {
		data = append(data, byte(pad))
	}
	NewAES128(key).CBCEncrypt(data, iv)
	out := make([]byte, 16+len(data))
	copy(out[:16], iv[:])
	copy(out[16:], data)
	return out
}

func (c *PlayReadyCDM) ParseLicense(session string, licenseXML []byte) ([]PlayReadyKey, error) {
	c.mu.Lock()
	_, ok := c.sessions[session]
	c.mu.Unlock()
	if !ok {
		return nil, errors.New("invalid CDM session")
	}
	payloads, err := extractLicensePayloads(licenseXML)
	if err != nil {
		return nil, err
	}
	if len(payloads) == 0 {
		return nil, errors.New("license XML contains no License payload")
	}
	out := make([]PlayReadyKey, 0, len(payloads))
	for _, p := range payloads {
		raw, err := Base64DecodeStrict(p)
		if err != nil {
			return nil, fmt.Errorf("decode XMR license: %w", err)
		}
		k, err := decryptXMRLicense(raw, c.device.encryption)
		if err != nil {
			return nil, err
		}
		out = append(out, k)
	}
	return out, nil
}

func ecc256Encrypt(pubX, pubY, ptX, ptY *big.Int) ([]byte, error) {
	curve := elliptic.P256()
	k, err := prEccGenerate()
	if err != nil {
		return nil, err
	}
	kBytes := bigIntTo32(k.d)
	p1X, p1Y := curve.ScalarBaseMult(kBytes[:])
	sX, sY := curve.ScalarMult(pubX, pubY, kBytes[:])
	p2X, p2Y := curve.Add(ptX, ptY, sX, sY)

	x1 := bigIntTo32(p1X)
	y1 := bigIntTo32(p1Y)
	x2 := bigIntTo32(p2X)
	y2 := bigIntTo32(p2Y)
	var out []byte
	out = append(out, utilToBytes(x1[:])...)
	out = append(out, utilToBytes(y1[:])...)
	out = append(out, utilToBytes(x2[:])...)
	out = append(out, utilToBytes(y2[:])...)
	return out, nil
}

func ecc256Decrypt(key *prEccKey, ciphertext []byte) ([]byte, error) {
	if len(ciphertext) < 128 {
		return nil, fmt.Errorf("ECC ciphertext is too short: %d", len(ciphertext))
	}
	curve := elliptic.P256()
	p1X := new(big.Int).SetBytes(ciphertext[0:32])
	p1Y := new(big.Int).SetBytes(ciphertext[32:64])
	p2X := new(big.Int).SetBytes(ciphertext[64:96])
	p2Y := new(big.Int).SetBytes(ciphertext[96:128])
	if !curve.IsOnCurve(p1X, p1Y) || !curve.IsOnCurve(p2X, p2Y) {
		return nil, errors.New("invalid ECC ciphertext point")
	}
	dBytes := bigIntTo32(key.d)
	sX, sY := curve.ScalarMult(p1X, p1Y, dBytes[:])
	negSY := new(big.Int).Sub(curve.Params().P, sY)
	negSY.Mod(negSY, curve.Params().P)
	decX, _ := curve.Add(p2X, p2Y, sX, negSY)
	dx := bigIntTo32(decX)
	return utilToBytes(dx[:]), nil
}

func ParsePlayReadyPSSH(input string) (string, error) {
	b64 := strings.TrimSpace(input)
	if idx := strings.Index(b64, "base64,"); idx != -1 {
		b64 = b64[idx+7:]
		if decoded, err := url.QueryUnescape(b64); err == nil {
			b64 = decoded
		}
		var sb strings.Builder
		for i := 0; i < len(b64); i++ {
			ch := b64[i]
			switch {
			case ch == '-':
				sb.WriteByte('+')
			case ch == '_':
				sb.WriteByte('/')
			case (ch >= 'A' && ch <= 'Z') || (ch >= 'a' && ch <= 'z') || (ch >= '0' && ch <= '9') || ch == '+' || ch == '/' || ch == '=':
				sb.WriteByte(ch)
			}
		}
		b64 = sb.String()
		for len(b64)%4 != 0 {
			b64 += "="
		}
	}

	data, err := Base64DecodeStrict(b64)
	if err != nil {
		return "", fmt.Errorf("decode PSSH base64: %w", err)
	}
	if len(data) == 0 {
		return "", errors.New("empty PSSH")
	}
	if h, ok, err := parsePlayReadyPSSHBox(data); ok {
		return h, err
	}
	if len(data) >= 2 && int(binary.LittleEndian.Uint16(data[0:2])) > 3 {
		return parsePlayReadyHeader(data)
	}
	if len(data) < 4 {
		return "", errors.New("truncated PlayReady object")
	}
	kind := int(binary.LittleEndian.Uint16(data[0:2]))
	objLen := int(binary.LittleEndian.Uint16(data[2:4]))
	if kind != 1 || 4+objLen > len(data) {
		return "", errors.New("invalid PlayReady object")
	}
	return decodeWRMHeader(data[4 : 4+objLen])
}

func parsePlayReadyPSSHBox(data []byte) (string, bool, error) {
	if len(data) < 32 || string(data[4:8]) != "pssh" {
		return "", false, nil
	}
	boxLen := int(binary.BigEndian.Uint32(data[0:4]))
	if boxLen < 32 || boxLen > len(data) {
		return "", true, errors.New("invalid pssh box length")
	}
	version := data[8]
	pos := 28
	if version == 1 {
		if pos+4 > boxLen {
			return "", true, errors.New("truncated pssh key id count")
		}
		count := int(binary.BigEndian.Uint32(data[pos : pos+4]))
		pos += 4
		if pos+count*16 > boxLen {
			return "", true, errors.New("invalid pssh key id count")
		}
		pos += count * 16
	}
	if pos+4 > boxLen {
		return "", true, errors.New("truncated pssh data length")
	}
	n := int(binary.BigEndian.Uint32(data[pos : pos+4]))
	pos += 4
	if pos+n > boxLen {
		return "", true, errors.New("invalid pssh data length")
	}
	body := data[pos : pos+n]
	if isPrintableUTF16LE(body) {
		h, err := decodeWRMHeader(body)
		return h, true, err
	}
	h, err := parsePlayReadyHeader(body)
	return h, true, err
}

func parsePlayReadyHeader(data []byte) (string, error) {
	if len(data) < 6 {
		return "", errors.New("truncated PlayReady header")
	}
	count := int(binary.LittleEndian.Uint16(data[4:6]))
	pos := 6
	first := ""
	for i := 0; i < count; i++ {
		if pos+4 > len(data) {
			return "", errors.New("truncated PlayReady object header")
		}
		kind := int(binary.LittleEndian.Uint16(data[pos : pos+2]))
		objLen := int(binary.LittleEndian.Uint16(data[pos+2 : pos+4]))
		pos += 4
		if pos+objLen > len(data) {
			return "", errors.New("invalid PlayReady object length")
		}
		if kind == 1 {
			h, err := decodeWRMHeader(data[pos : pos+objLen])
			if err != nil {
				return "", err
			}
			if first == "" {
				first = h
			}
		}
		pos += objLen
	}
	if first == "" {
		return "", errors.New("PlayReady header has no type 1 object")
	}
	return first, nil
}

func decodeUTF16LE(data []byte) (string, error) {
	if len(data)%2 != 0 {
		return "", errors.New("UTF-16LE data has odd length")
	}
	words := make([]uint16, len(data)/2)
	for i := range words {
		words[i] = binary.LittleEndian.Uint16(data[i*2 : i*2+2])
	}
	return string(utf16.Decode(words)), nil
}

func isPrintableUTF16LE(data []byte) bool {
	s, err := decodeUTF16LE(data)
	if err != nil {
		return false
	}
	for _, r := range s {
		if r < ' ' || r > '~' {
			return false
		}
	}
	return true
}

func decodeWRMHeader(data []byte) (string, error) {
	if len(data) >= 2 && data[0] == 0xff && data[1] == 0xfe {
		data = data[2:]
	}
	header, err := decodeUTF16LE(data)
	if err != nil {
		return "", err
	}
	if _, err := wrmHeaderVersion(header); err != nil {
		return "", err
	}
	return header, nil
}

func wrmHeaderVersion(header string) (string, error) {
	toks, err := tokenizeXML([]byte(header))
	if err != nil {
		return "", fmt.Errorf("invalid WRMHEADER XML: %w", err)
	}
	for _, t := range toks {
		if t.kind == xmlStart {
			for _, attr := range t.attrs {
				if attr[0] == "version" && attr[1] != "" {
					return attr[1], nil
				}
			}
			return "", errors.New("WRMHEADER has no version")
		}
	}
	return "", errors.New("invalid WRMHEADER XML: EOF")
}

func extractLicensePayloads(licenseXML []byte) ([]string, error) {
	toks, err := tokenizeXML(licenseXML)
	if err != nil {
		return nil, err
	}
	var path []string
	var payloads []string
	capturing := false
	var cur strings.Builder

	for _, t := range toks {
		switch t.kind {
		case xmlStart:
			if t.name == "License" && len(path) > 0 && path[len(path)-1] == "Licenses" {
				if t.empty {
					payloads = append(payloads, "")
				} else {
					capturing = true
					cur.Reset()
				}
			}
			if !t.empty {
				path = append(path, t.name)
			}
		case xmlText:
			if capturing {
				cur.WriteString(t.text)
			}
		case xmlEnd:
			if t.name == "License" && capturing {
				payloads = append(payloads, strings.TrimSpace(cur.String()))
				capturing = false
				cur.Reset()
			}
			if len(path) > 0 {
				path = path[:len(path)-1]
			}
		}
	}
	return payloads, nil
}

type xmrObject struct {
	kind uint16
	data []byte
}

func parseXMRObjects(data []byte, out *[]xmrObject) error {
	pos := 0
	for pos < len(data) {
		if len(data)-pos < 8 {
			return errors.New("truncated XMR object header")
		}
		flags := binary.BigEndian.Uint16(data[pos : pos+2])
		kind := binary.BigEndian.Uint16(data[pos+2 : pos+4])
		objLen := int(binary.BigEndian.Uint32(data[pos+4 : pos+8]))
		pos += 8
		if objLen < 8 || objLen-8 > len(data)-pos {
			return errors.New("invalid XMR object length")
		}
		payload := data[pos : pos+objLen-8]
		*out = append(*out, xmrObject{kind: kind, data: payload})
		if flags == 2 || flags == 3 {
			if err := parseXMRObjects(payload, out); err != nil {
				return err
			}
		}
		pos += objLen - 8
	}
	return nil
}

func decryptXMRLicense(raw []byte, encryption *prEccKey) (PlayReadyKey, error) {
	if len(raw) < 24 || string(raw[:4]) != "XMR\x00" {
		return PlayReadyKey{}, errors.New("invalid XMR license header")
	}
	var objects []xmrObject
	if err := parseXMRObjects(raw[24:], &objects); err != nil {
		return PlayReadyKey{}, err
	}
	findFirst := func(kind uint16) ([]byte, bool) {
		for _, o := range objects {
			if o.kind == kind {
				return o.data, true
			}
		}
		return nil, false
	}

	devData, ok := findFirst(0x002a)
	if !ok {
		return PlayReadyKey{}, errors.New("XMR object 0x002a not found")
	}
	if len(devData) < 4 {
		return PlayReadyKey{}, errors.New("truncated XMR ECC device key")
	}
	n := int(binary.BigEndian.Uint16(devData[2:4]))
	if len(devData) < 4+n {
		return PlayReadyKey{}, errors.New("invalid XMR ECC device key length")
	}
	if !bytes.Equal(devData[4:4+n], encryption.publicBytes()) {
		return PlayReadyKey{}, errors.New("XMR public encryption key does not match device")
	}

	contentData, ok := findFirst(0x000a)
	if !ok {
		return PlayReadyKey{}, errors.New("XMR object 0x000a not found")
	}
	if len(contentData) < 22 {
		return PlayReadyKey{}, errors.New("truncated XMR content key")
	}
	keyID := contentData[:16]
	cipherType := binary.BigEndian.Uint16(contentData[18:20])
	encLen := int(binary.BigEndian.Uint16(contentData[20:22]))
	if len(contentData) < 22+encLen {
		return PlayReadyKey{}, errors.New("invalid XMR content key length")
	}
	encrypted := contentData[22 : 22+encLen]
	if cipherType != 3 && cipherType != 4 && cipherType != 6 {
		return PlayReadyKey{}, fmt.Errorf("unsupported XMR cipher type %d", cipherType)
	}
	decrypted, err := ecc256Decrypt(encryption, encrypted)
	if err != nil {
		return PlayReadyKey{}, err
	}
	if len(decrypted) < 32 {
		return PlayReadyKey{}, errors.New("decrypted XMR content key is too short")
	}
	var integrity, key [16]byte
	copy(integrity[:], decrypted[0:16])
	copy(key[:], decrypted[16:32])

	if auxData, hasAux := findFirst(0x0051); hasAux {
		even := make([]byte, 0, (len(decrypted)+1)/2)
		odd := make([]byte, 0, len(decrypted)/2)
		for i, b := range decrypted {
			if i%2 == 0 {
				even = append(even, b)
			} else {
				odd = append(odd, b)
			}
		}
		if len(even) < 16 || len(odd) < 16 {
			return PlayReadyKey{}, errors.New("scalable XMR integrity key is too short")
		}
		copy(integrity[:], even[:16])
		copy(key[:], odd[:16])
		if cipherType == 6 {
			auxKey, err := parseAuxKey(auxData)
			if err != nil {
				return PlayReadyKey{}, err
			}
			key, integrity, err = unwrapSymmetricKey(encrypted, key, auxKey)
			if err != nil {
				return PlayReadyKey{}, err
			}
		}
	}

	sigData, ok := findFirst(0x000b)
	if !ok {
		return PlayReadyKey{}, errors.New("XMR object 0x000b not found")
	}
	if len(sigData) < 4 {
		return PlayReadyKey{}, errors.New("truncated XMR signature")
	}
	sigLen := int(binary.BigEndian.Uint16(sigData[2:4]))
	if len(sigData) < 4+sigLen {
		return PlayReadyKey{}, errors.New("invalid XMR signature length")
	}
	excluded := sigLen + 12
	if excluded > len(raw) {
		return PlayReadyKey{}, errors.New("invalid XMR signature length")
	}
	mac := AESCMAC(integrity, raw[:len(raw)-excluded])
	if !bytes.Equal(mac[:], sigData[4:4+sigLen]) {
		return PlayReadyKey{}, errors.New("XMR license integrity signature does not match")
	}
	return PlayReadyKey{
		KeyID: canonicalUUIDHex(keyID),
		Key:   key,
	}, nil
}

func parseAuxKey(data []byte) ([16]byte, error) {
	var out [16]byte
	if len(data) < 2 {
		return out, errors.New("truncated XMR auxiliary key object")
	}
	if binary.BigEndian.Uint16(data[0:2]) < 1 {
		return out, errors.New("XMR auxiliary key object is empty")
	}
	if len(data) < 22 {
		return out, errors.New("invalid XMR auxiliary key object")
	}
	copy(out[:], data[6:22])
	return out, nil
}

func unwrapSymmetricKey(encrypted []byte, key, aux [16]byte) (outKey, outIntegrity [16]byte, err error) {
	if len(encrypted) < 176 {
		return outKey, outIntegrity, errors.New("symmetric scalable XMR content key is too short")
	}
	magicZero := [16]byte{0x7e, 0xe9, 0xed, 0x4a, 0xf7, 0x73, 0x22, 0x4f, 0x00, 0xb8, 0xea, 0x7e, 0xfb, 0x02, 0x7c, 0xbb}
	ecb := func(k [16]byte, data []byte) ([]byte, error) {
		if len(data) == 0 || len(data)%16 != 0 {
			return nil, errors.New("AES-ECB plaintext length must be a non-zero multiple of 16")
		}
		d := make([]byte, len(data))
		copy(d, data)
		NewAES128(k).ECBEncrypt(d)
		return d, nil
	}

	var rgb [16]byte
	for i := 0; i < 16; i++ {
		rgb[i] = key[i] ^ magicZero[i]
	}
	primeBytes, err := ecb(key, rgb[:])
	if err != nil {
		return outKey, outIntegrity, err
	}
	var prime [16]byte
	copy(prime[:], primeBytes)

	uplinkBytes, err := ecb(prime, aux[:])
	if err != nil {
		return outKey, outIntegrity, err
	}
	var uplink [16]byte
	copy(uplink[:], uplinkBytes)

	secBytes, err := ecb(key, encrypted[128:144])
	if err != nil {
		return outKey, outIntegrity, err
	}
	var secondary [16]byte
	copy(secondary[:], secBytes)

	step1, err := ecb(uplink, encrypted[144:])
	if err != nil {
		return outKey, outIntegrity, err
	}
	leaf, err := ecb(secondary, step1)
	if err != nil {
		return outKey, outIntegrity, err
	}
	if len(leaf) < 32 {
		return outKey, outIntegrity, errors.New("embedded symmetric XMR leaf license is too short")
	}
	copy(outKey[:], leaf[16:32])
	copy(outIntegrity[:], leaf[0:16])
	return outKey, outIntegrity, nil
}

func canonicalUUIDHex(raw []byte) string {
	if len(raw) != 16 {
		return hex.EncodeToString(raw)
	}
	out := make([]byte, 16)
	copy(out, raw)
	out[0], out[1], out[2], out[3] = out[3], out[2], out[1], out[0]
	out[4], out[5] = out[5], out[4]
	out[6], out[7] = out[7], out[6]
	return hex.EncodeToString(out)
}

type xmlTokenKind int

const (
	xmlStart xmlTokenKind = iota
	xmlEnd
	xmlText
)

type xmlToken struct {
	kind  xmlTokenKind
	name  string
	attrs [][2]string
	empty bool
	text  string
}

func xmlLocalName(name string) string {
	if idx := strings.LastIndexByte(name, ':'); idx != -1 {
		return name[idx+1:]
	}
	return name
}

func xmlUnescape(s string) (string, error) {
	var out strings.Builder
	out.Grow(len(s))
	rest := s
	for {
		i := strings.IndexByte(rest, '&')
		if i == -1 {
			out.WriteString(rest)
			return out.String(), nil
		}
		out.WriteString(rest[:i])
		end := strings.IndexByte(rest[i:], ';')
		if end == -1 {
			return "", errors.New("invalid character entity")
		}
		entity := rest[i+1 : i+end]
		switch {
		case entity == "lt":
			out.WriteByte('<')
		case entity == "gt":
			out.WriteByte('>')
		case entity == "amp":
			out.WriteByte('&')
		case entity == "quot":
			out.WriteByte('"')
		case entity == "apos":
			out.WriteByte('\'')
		case strings.HasPrefix(entity, "#x"):
			v, err := strconv.ParseUint(entity[2:], 16, 32)
			if err != nil || !utf8.ValidRune(rune(v)) {
				return "", errors.New("invalid character entity")
			}
			out.WriteRune(rune(v))
		case strings.HasPrefix(entity, "#"):
			v, err := strconv.ParseUint(entity[1:], 10, 32)
			if err != nil || !utf8.ValidRune(rune(v)) {
				return "", errors.New("invalid character entity")
			}
			out.WriteRune(rune(v))
		default:
			return "", fmt.Errorf("invalid character entity &%s;", entity)
		}
		rest = rest[i+end+1:]
	}
}

func tokenizeXML(data []byte) ([]xmlToken, error) {
	if !utf8.Valid(data) {
		return nil, errors.New("XML is not UTF-8")
	}
	rest := strings.TrimPrefix(string(data), "\uFEFF")
	var out []xmlToken
	depth := 0

	for len(rest) > 0 {
		lt := strings.IndexByte(rest, '<')
		if lt == -1 {
			txt, err := xmlUnescape(rest)
			if err != nil {
				return nil, err
			}
			out = append(out, xmlToken{kind: xmlText, text: txt})
			break
		}
		if lt > 0 {
			txt, err := xmlUnescape(rest[:lt])
			if err != nil {
				return nil, err
			}
			out = append(out, xmlToken{kind: xmlText, text: txt})
		}
		rest = rest[lt:]
		switch {
		case strings.HasPrefix(rest, "<!--"):
			e := strings.Index(rest[4:], "-->")
			if e == -1 {
				return nil, errors.New("unterminated comment")
			}
			rest = rest[4+e+3:]
		case strings.HasPrefix(rest, "<![CDATA["):
			e := strings.Index(rest[9:], "]]>")
			if e == -1 {
				return nil, errors.New("unterminated CDATA section")
			}
			out = append(out, xmlToken{kind: xmlText, text: rest[9 : 9+e]})
			rest = rest[9+e+3:]
		case strings.HasPrefix(rest, "<?") || strings.HasPrefix(rest, "<!"):
			e := strings.IndexByte(rest, '>')
			if e == -1 {
				return nil, errors.New("unexpected EOF")
			}
			rest = rest[e+1:]
		case strings.HasPrefix(rest, "</"):
			e := strings.IndexByte(rest[2:], '>')
			if e == -1 {
				return nil, errors.New("unexpected EOF")
			}
			if depth == 0 {
				return nil, fmt.Errorf("unexpected end element </%s>", strings.TrimSpace(rest[2:2+e]))
			}
			depth--
			out = append(out, xmlToken{kind: xmlEnd, name: xmlLocalName(strings.TrimSpace(rest[2 : 2+e]))})
			rest = rest[2+e+1:]
		default:
			body := rest[1:]
			end := -1
			var quote byte
			for i := 0; i < len(body); i++ {
				ch := body[i]
				if quote == 0 {
					if ch == '"' || ch == '\'' {
						quote = ch
					} else if ch == '>' {
						end = i
						break
					}
				} else if ch == quote {
					quote = 0
				}
			}
			if end == -1 {
				return nil, errors.New("unexpected EOF")
			}
			tag := body[:end]
			empty := strings.HasSuffix(tag, "/")
			if empty {
				tag = tag[:len(tag)-1]
			}
			nameEnd := strings.IndexAny(tag, " \t\r\n")
			if nameEnd == -1 {
				nameEnd = len(tag)
			}
			name := tag[:nameEnd]
			if name == "" {
				return nil, errors.New("invalid XML name")
			}
			var attrs [][2]string
			a := strings.TrimLeft(tag[nameEnd:], " \t\r\n")
			for len(a) > 0 {
				eq := strings.IndexByte(a, '=')
				if eq == -1 {
					return nil, errors.New("attribute without value")
				}
				key := strings.TrimSpace(a[:eq])
				v := strings.TrimLeft(a[eq+1:], " \t\r\n")
				if len(v) == 0 || (v[0] != '"' && v[0] != '\'') {
					return nil, errors.New("unquoted attribute value")
				}
				q := v[0]
				closeIdx := strings.IndexByte(v[1:], q)
				if closeIdx == -1 {
					return nil, errors.New("unterminated attribute value")
				}
				val, err := xmlUnescape(v[1 : 1+closeIdx])
				if err != nil {
					return nil, err
				}
				attrs = append(attrs, [2]string{xmlLocalName(key), val})
				a = strings.TrimLeft(v[closeIdx+2:], " \t\r\n")
			}
			if !empty {
				depth++
			}
			out = append(out, xmlToken{kind: xmlStart, name: xmlLocalName(name), attrs: attrs, empty: empty})
			rest = body[end+1:]
		}
	}
	if depth != 0 {
		return nil, errors.New("unexpected EOF")
	}
	return out, nil
}