package lyrics

import (
	"fmt"
	"html"
	"math"
	"regexp"
	"sort"
	"strconv"
	"strings"
	"unicode"
)

type timedToken struct {
	start              float64
	end                float64
	text               string
	isBG               bool
	hasSpaceAfter      bool
	hasBreakPunctAfter bool
}

type spanFrame struct {
	tagStart      int
	contentStart  int
	hasBegin      bool
	begin         float64
	hasEnd        bool
	end           float64
	hasTimedChild bool
	isBG          bool
	bgGroup       int
}

type leafSpan struct {
	startByte  int
	endByte    int
	innerStart int
	innerEnd   int
	beginSec   float64
	endSec     float64
	isBG       bool
	bgGroup    int
}

var (
	transDivAnyRe   = regexp.MustCompile(`(?is)<div[^>]*ttm:role="x-translation"[^>]*>(.*?)</div>`)
	langAttrRe      = regexp.MustCompile(`(?i)xml:lang="([^"]+)"`)
	transOldScopeRe = regexp.MustCompile(`(?is)<translations[^>]*>(.*?)</translations>`)
	transOldNodeRe  = regexp.MustCompile(`(?is)<translation[^>]*>(.*?)</translation>`)
	pPatternRe      = regexp.MustCompile(`(?is)<p\b([^>]*)>(.*?)</p>`)
	beginAttrRe     = regexp.MustCompile(`(?i)begin="([^"]+)"`)
	endAttrRe       = regexp.MustCompile(`(?i)end="([^"]+)"`)
	xmlTagRe        = regexp.MustCompile(`<[^>]+>`)
	itunesKeyRe     = regexp.MustCompile(`(?i)itunes:key="([^"]+)"`)
	multiSpaceRe    = regexp.MustCompile(` +`)
	hasTransRe      = regexp.MustCompile(`(?i)(<text[^>]*for=|ttm:role="x-translation")`)
	neteaseTSRe     = regexp.MustCompile(`^(?:\[-?\d{1,3}:\d{2}(?:[.:]\d{1,4})?(?:-\d+)?\]\s*)+`)
	wordTSRe        = regexp.MustCompile(`<-?\d{1,3}:\d{2}(?:[.:]\d{1,4})?(?:-\d+)?>`)
	lrcMetaTagRe    = regexp.MustCompile(`^\[[A-Za-z][A-Za-z0-9_-]*:[^\]]*\]$`)
	lrcLineRe       = regexp.MustCompile(`^\[(\d{2,}):(\d{2})(?:[.:](\d{1,3}))?\](.*)`)
	audioTagRe      = regexp.MustCompile(`(?is)<audio\b([^>]*)>`)
	roleSpatialRe   = regexp.MustCompile(`(?i)\brole\s*=\s*["']spatial["']`)
	lyricOffsetRe   = regexp.MustCompile(`(?i)\blyricOffset\s*=\s*["']([^"']+)["']`)
)

func lyricLangParamFor(sf string) string {
	switch sf {
	case "jp", "ja":
		return "ja-JP,ja;q=0.9"
	case "kr", "ko":
		return "ko-KR,ko;q=0.9"
	case "tw":
		return "zh-Hant-TW,zh-Hant;q=0.9"
	case "hk":
		return "zh-Hant-HK,zh-Hant;q=0.9"
	case "mo":
		return "zh-Hant-MO,zh-Hant;q=0.9"
	case "cn":
		return "zh-Hans-CN,zh-Hans;q=0.9"
	case "de":
		return "de-DE,de;q=0.9"
	case "es", "mx":
		return "es-ES,es;q=0.9"
	case "fr":
		return "fr-FR,fr;q=0.9"
	case "it":
		return "it-IT,it;q=0.9"
	case "ru":
		return "ru-RU,ru;q=0.9"
	case "br":
		return "pt-BR,pt;q=0.9"
	case "pt":
		return "pt-PT,pt;q=0.9"
	case "nl":
		return "nl-NL,nl;q=0.9"
	case "se", "sv":
		return "sv-SE,sv;q=0.9"
	case "tr":
		return "tr-TR,tr;q=0.9"
	case "id":
		return "id-ID,id;q=0.9"
	case "th":
		return "th-TH,th;q=0.9"
	case "vn", "vi":
		return "vi-VN,vi;q=0.9"
	default:
		return "en-US,en;q=0.9"
	}
}

func lyricTargetPrefixFor(sf string) string {
	switch sf {
	case "jp", "ja":
		return "ja"
	case "kr", "ko":
		return "ko"
	case "fr":
		return "fr"
	case "de":
		return "de"
	case "es", "mx":
		return "es"
	case "it":
		return "it"
	case "ru":
		return "ru"
	case "br", "pt":
		return "pt"
	case "nl":
		return "nl"
	case "se", "sv":
		return "sv"
	case "tr":
		return "tr"
	case "id":
		return "id"
	case "th":
		return "th"
	case "vn", "vi":
		return "vi"
	default:
		return "en"
	}
}

func parseTimeSeconds(timeStr string) (float64, bool) {
	cleaned := strings.TrimSuffix(strings.TrimSpace(timeStr), "s")
	if strings.Contains(cleaned, ":") {
		parts := strings.Split(cleaned, ":")
		if len(parts) < 2 {
			return 0, false
		}
		s, err := strconv.ParseFloat(parts[len(parts)-1], 64)
		if err != nil {
			return 0, false
		}
		m, err := strconv.ParseFloat(parts[len(parts)-2], 64)
		if err != nil {
			return 0, false
		}
		if len(parts) > 2 {
			h, err := strconv.ParseFloat(parts[len(parts)-3], 64)
			if err != nil {
				return 0, false
			}
			m += h * 60.0
		}
		return m*60.0 + s, true
	}
	v, err := strconv.ParseFloat(cleaned, 64)
	if err != nil {
		return 0, false
	}
	return v, true
}

func formatTimeParts(secs float64) (uint64, uint64, uint64) {
	if secs < 0 {
		secs = 0
	}
	totalCS := uint64(math.Round(secs * 100.0))
	m := totalCS / 6000
	rem := totalCS % 6000
	return m, rem / 100, rem % 100
}

func formatLineTime(secs float64) string {
	m, s, cs := formatTimeParts(secs)
	return fmt.Sprintf("[%02d:%02d.%02d]", m, s, cs)
}

func formatWordTime(secs float64) string {
	m, s, cs := formatTimeParts(secs)
	return fmt.Sprintf("<%02d:%02d.%02d>", m, s, cs)
}

func convertTimeWithOffset(timeStr string, offsetSec float64) string {
	secs, ok := parseTimeSeconds(timeStr)
	if !ok {
		return "[00:00.00]"
	}
	v := secs + offsetSec
	if v < 0 {
		v = 0
	}
	return formatLineTime(v)
}

func formatTTMLAttrTime(secs float64) string {
	if secs < 0 {
		secs = 0
	}
	totalMS := uint64(math.Round(secs * 1000.0))
	h := totalMS / 3600000
	rem := totalMS % 3600000
	m := rem / 60000
	rem %= 60000
	s := rem / 1000
	ms := rem % 1000
	if h > 0 {
		return fmt.Sprintf("%d:%02d:%02d.%03d", h, m, s, ms)
	}
	return fmt.Sprintf("%02d:%02d.%03d", m, s, ms)
}

func buildTimedTranslationTTMLNode(transXML string, origTokens []timedToken, lineBeginSec, lineEndSec float64, hasLineEnd bool) string {
	aligned := alignTranslationXMLToTTML(transXML, origTokens)
	if strings.TrimSpace(aligned) == "" {
		return ""
	}
	var b strings.Builder
	b.WriteString(`<p ttm:role="x-translation" begin="`)
	b.WriteString(formatTTMLAttrTime(lineBeginSec))
	if hasLineEnd && lineEndSec >= lineBeginSec {
		b.WriteString(`" end="`)
		b.WriteString(formatTTMLAttrTime(lineEndSec))
	}
	b.WriteString(`">`)

	cursor := 0
	matches := wordTSRe.FindAllStringIndex(aligned, -1)
	if len(matches) == 0 {
		b.WriteString(html.EscapeString(aligned))
		b.WriteString(`</p>`)
		return b.String()
	}

	var pendingText strings.Builder
	var curStart float64
	hasCurStart := false

	for _, loc := range matches {
		if loc[0] > cursor {
			pendingText.WriteString(aligned[cursor:loc[0]])
		}
		tsStr := aligned[loc[0]+1 : loc[1]-1]
		tsSec, ok := parseTimeSeconds(tsStr)
		if ok {
			if !hasCurStart {
				curStart = tsSec
				hasCurStart = true
			} else {
				txt := pendingText.String()
				pendingText.Reset()
				if txt != "" {
					if tsSec > curStart {
						b.WriteString(fmt.Sprintf(`<span begin="%s" end="%s">%s</span>`, formatTTMLAttrTime(curStart), formatTTMLAttrTime(tsSec), html.EscapeString(txt)))
					} else {
						b.WriteString(html.EscapeString(txt))
					}
				}
				curStart = tsSec
			}
		}
		cursor = loc[1]
	}

	if cursor < len(aligned) {
		pendingText.WriteString(aligned[cursor:])
	}
	if remTxt := pendingText.String(); remTxt != "" {
		if hasCurStart && lineEndSec > curStart {
			b.WriteString(fmt.Sprintf(`<span begin="%s" end="%s">%s</span>`, formatTTMLAttrTime(curStart), formatTTMLAttrTime(lineEndSec), html.EscapeString(remTxt)))
		} else {
			b.WriteString(html.EscapeString(remTxt))
		}
	}

	b.WriteString(`</p>`)
	return b.String()
}

func isCJK(c rune) bool {
	return (c >= 0x4E00 && c <= 0x9FFF) ||
		(c >= 0x3400 && c <= 0x4DBF) ||
		(c >= 0x3040 && c <= 0x30FF) ||
		(c >= 0xAC00 && c <= 0xD7AF)
}

func isAlnum(c rune) bool {
	return unicode.IsLetter(c) || unicode.IsNumber(c)
}

func isASCIIAlpha(c rune) bool {
	return (c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z')
}

func isASCIIByteSpace(b byte) bool {
	return b == ' ' || b == '\t' || b == '\n' || b == '\r' || b == '\f'
}

func isPhraseBreakPunct(c rune) bool {
	switch c {
	case ',', '，', '、', ';', '；', ':', '：', '!', '！', '?', '？', '…', '—', '。':
		return true
	}
	return false
}

func isOpenPunct(c rune) bool {
	switch c {
	case '(', '（', '[', '【', '《', '「', '『', '“', '‘', '‹', '«':
		return true
	}
	return false
}

func isTrailPunct(c rune) bool {
	switch c {
	case ')', '）', ']', '】', '》', '」', '』', '”', '’', '›', '»',
		',', '，', '.', '。', '、', ';', '；', ':', '：', '!', '！',
		'?', '？', '…', '—', '~', '～':
		return true
	}
	return false
}

func findTagClose(s string, start int) int {
	var quote byte
	for i := start; i < len(s); i++ {
		b := s[i]
		if quote != 0 {
			if b == quote {
				quote = 0
			}
		} else if b == '"' || b == '\'' {
			quote = b
		} else if b == '>' {
			return i
		}
	}
	return -1
}

func ExtractSpatialLyricOffset(ttml string) float64 {
	for _, m := range audioTagRe.FindAllStringSubmatch(ttml, -1) {
		attrs := m[1]
		if roleSpatialRe.MatchString(attrs) {
			if off := lyricOffsetRe.FindStringSubmatch(attrs); len(off) >= 2 {
				raw := strings.TrimSuffix(strings.TrimSpace(off[1]), "s")
				if val, err := strconv.ParseFloat(raw, 64); err == nil && !math.IsNaN(val) && !math.IsInf(val, 0) {
					return val
				}
			}
		}
	}
	return 0.0
}

func hasTTMRole(attrs, role string) bool {
	lower := strings.ToLower(attrs)
	return strings.Contains(lower, `ttm:role="`+role+`"`) || strings.Contains(lower, `ttm:role='`+role+`'`)
}

func hasOuterParens(text string) bool {
	chars := []rune(strings.TrimSpace(text))
	if len(chars) < 2 {
		return false
	}
	open := chars[0]
	var closeCh rune
	switch open {
	case '(':
		closeCh = ')'
	case '（':
		closeCh = '）'
	default:
		return false
	}
	if chars[len(chars)-1] != closeCh {
		return false
	}
	depth := 0
	for idx, ch := range chars {
		if ch == open {
			depth++
		} else if ch == closeCh {
			depth--
			if depth == 0 {
				return idx == len(chars)-1
			}
		}
	}
	return false
}

func ensureBGParens(text string) string {
	trimmed := strings.TrimSpace(text)
	if trimmed == "" || hasOuterParens(trimmed) {
		return trimmed
	}
	return "(" + trimmed + ")"
}

func insertCPInLeadingParen(text string) string {
	trimmed := strings.TrimLeftFunc(text, unicode.IsSpace)
	if trimmed == "" {
		return text
	}
	leadingWS := text[:len(text)-len(trimmed)]
	runes := []rune(trimmed)
	first := runes[0]
	if first == '(' || first == '（' {
		openStr := string(first)
		rest := strings.TrimLeftFunc(trimmed[len(openStr):], unicode.IsSpace)
		if strings.HasPrefix(rest, "CP：") || strings.HasPrefix(rest, "CP:") {
			return text
		}
		return leadingWS + openStr + "CP：" + rest
	}
	if strings.HasPrefix(trimmed, "CP：") || strings.HasPrefix(trimmed, "CP:") {
		return text
	}
	return leadingWS + "CP：" + trimmed
}

func formatBGCP(text string) string {
	return insertCPInLeadingParen(ensureBGParens(text))
}

func decodePlainXML(xmlStr string) string {
	stripped := xmlTagRe.ReplaceAllString(xmlStr, "")
	decoded := html.UnescapeString(stripped)
	return strings.TrimSpace(multiSpaceRe.ReplaceAllString(decoded, " "))
}

func splitRoleSpans(xmlStr, role string) (mainOut string, extracted []string, firstRoleBeforeMain bool) {
	n := len(xmlStr)
	var mainBuf strings.Builder
	mainBuf.Grow(n)

	seenMainText := false
	cursor := 0
	depth := 0
	capturing := false
	captureDepth := 0
	captureOuterStart := 0
	captureInnerStart := 0

	i := 0
	for i < n {
		if xmlStr[i] == '<' {
			if i+5 <= n &&
				strings.EqualFold(xmlStr[i+1:i+5], "span") &&
				(i+5 == n || isASCIIByteSpace(xmlStr[i+5]) || xmlStr[i+5] == '>' || xmlStr[i+5] == '/') {
				if gt := findTagClose(xmlStr, i+5); gt != -1 {
					selfClosing := gt > i+5 && xmlStr[gt-1] == '/'
					if !selfClosing {
						depth++
						if !capturing && hasTTMRole(xmlStr[i+5:gt], role) {
							beforeChunk := xmlStr[cursor:i]
							if strings.TrimSpace(xmlTagRe.ReplaceAllString(beforeChunk, "")) != "" {
								seenMainText = true
							}
							if len(extracted) == 0 && !seenMainText {
								firstRoleBeforeMain = true
							}
							mainBuf.WriteString(beforeChunk)
							capturing = true
							captureDepth = depth
							captureOuterStart = i
							captureInnerStart = gt + 1
						}
					}
					i = gt + 1
					continue
				}
			} else if i+6 <= n &&
				strings.EqualFold(xmlStr[i+1:i+6], "/span") &&
				(i+6 == n || isASCIIByteSpace(xmlStr[i+6]) || xmlStr[i+6] == '>') {
				if gt := findTagClose(xmlStr, i+6); gt != -1 {
					if capturing && depth == captureDepth {
						extracted = append(extracted, xmlStr[captureInnerStart:i])
						cursor = gt + 1
						capturing = false
					}
					if depth > 0 {
						depth--
					}
					i = gt + 1
					continue
				}
			}
		}
		i++
	}

	if capturing {
		mainBuf.WriteString(xmlStr[captureOuterStart:])
	} else if cursor < n {
		mainBuf.WriteString(xmlStr[cursor:])
	}
	return mainBuf.String(), extracted, firstRoleBeforeMain
}

func splitParenBG(text string, bgFirst bool) (string, string, bool) {
	chars := []rune(strings.TrimSpace(text))
	if len(chars) < 3 {
		return "", "", false
	}
	if !bgFirst {
		last := chars[len(chars)-1]
		var openCh rune
		switch last {
		case ')':
			openCh = '('
		case '）':
			openCh = '（'
		default:
			return "", "", false
		}
		depth := 0
		openIdx := -1
		for idx := len(chars) - 1; idx >= 0; idx-- {
			if chars[idx] == last {
				depth++
			} else if chars[idx] == openCh {
				depth--
				if depth == 0 {
					openIdx = idx
					break
				}
			}
		}
		if openIdx <= 0 || openIdx+2 > len(chars)-1 {
			return "", "", false
		}
		mainPart := strings.TrimSpace(string(chars[:openIdx]))
		bgPart := strings.TrimSpace(string(chars[openIdx:]))
		if mainPart != "" && bgPart != "" {
			return mainPart, bgPart, true
		}
	} else {
		first := chars[0]
		var closeCh rune
		switch first {
		case '(':
			closeCh = ')'
		case '（':
			closeCh = '）'
		default:
			return "", "", false
		}
		depth := 0
		closeIdx := -1
		for idx, ch := range chars {
			if ch == first {
				depth++
			} else if ch == closeCh {
				depth--
				if depth == 0 {
					closeIdx = idx
					break
				}
			}
		}
		if closeIdx <= 1 || closeIdx+1 >= len(chars) {
			return "", "", false
		}
		bgPart := strings.TrimSpace(string(chars[:closeIdx+1]))
		mainPart := strings.TrimSpace(string(chars[closeIdx+1:]))
		if mainPart != "" && bgPart != "" {
			return mainPart, bgPart, true
		}
	}
	return "", "", false
}

func extractTTMLLine(xmlContent string, markBGPrefix bool, offsetSec float64) (string, []timedToken) {
	if xmlContent == "" {
		return "", nil
	}
	n := len(xmlContent)
	var stack []spanFrame
	var leaves []leafSpan
	bgGroupCounter := 0

	i := 0
	for i < n {
		if xmlContent[i] == '<' {
			if i+5 <= n &&
				strings.EqualFold(xmlContent[i+1:i+5], "span") &&
				(i+5 == n || isASCIIByteSpace(xmlContent[i+5]) || xmlContent[i+5] == '>' || xmlContent[i+5] == '/') {
				if gt := findTagClose(xmlContent, i+5); gt != -1 {
					selfClosing := gt > i+5 && xmlContent[gt-1] == '/'
					if !selfClosing {
						attrs := xmlContent[i+5 : gt]
						var hasB, hasE bool
						var bSec, eSec float64
						if m := beginAttrRe.FindStringSubmatch(attrs); len(m) >= 2 {
							if v, ok := parseTimeSeconds(m[1]); ok {
								hasB = true
								bSec = math.Max(0, v+offsetSec)
							}
						}
						if m := endAttrRe.FindStringSubmatch(attrs); len(m) >= 2 {
							if v, ok := parseTimeSeconds(m[1]); ok {
								hasE = true
								eSec = math.Max(0, v+offsetSec)
							}
						}
						parentBG := 0
						if len(stack) > 0 {
							parentBG = stack[len(stack)-1].bgGroup
						}
						isThisBG := hasTTMRole(attrs, "x-bg")
						bgGroup := parentBG
						if isThisBG && parentBG == 0 {
							bgGroupCounter++
							bgGroup = bgGroupCounter
						}
						stack = append(stack, spanFrame{
							tagStart:     i,
							contentStart: gt + 1,
							hasBegin:     hasB,
							begin:        bSec,
							hasEnd:       hasE,
							end:          eSec,
							isBG:         bgGroup > 0,
							bgGroup:      bgGroup,
						})
					}
					i = gt + 1
					continue
				}
			} else if i+6 <= n &&
				strings.EqualFold(xmlContent[i+1:i+6], "/span") &&
				(i+6 == n || isASCIIByteSpace(xmlContent[i+6]) || xmlContent[i+6] == '>') {
				if gt := findTagClose(xmlContent, i+6); gt != -1 {
					if len(stack) > 0 {
						frame := stack[len(stack)-1]
						stack = stack[:len(stack)-1]
						if frame.hasBegin && frame.hasEnd {
							if !frame.hasTimedChild {
								if len(stack) > 0 {
									stack[len(stack)-1].hasTimedChild = true
								}
								leaves = append(leaves, leafSpan{
									startByte:  frame.tagStart,
									endByte:    gt + 1,
									innerStart: frame.contentStart,
									innerEnd:   i,
									beginSec:   frame.begin,
									endSec:     frame.end,
									isBG:       frame.isBG,
									bgGroup:    frame.bgGroup,
								})
							} else if len(stack) > 0 {
								stack[len(stack)-1].hasTimedChild = true
							}
						} else if frame.hasTimedChild && len(stack) > 0 {
							stack[len(stack)-1].hasTimedChild = true
						}
					}
					i = gt + 1
					continue
				}
			}
		}
		i++
	}

	if len(leaves) == 0 {
		if markBGPrefix {
			mainXML, bgXMLs, bgFirst := splitRoleSpans(xmlContent, "x-bg")
			if len(bgXMLs) > 0 {
				mainPlain := decodePlainXML(mainXML)
				var bgParts []string
				for _, bx := range bgXMLs {
					if p := decodePlainXML(bx); p != "" {
						bgParts = append(bgParts, formatBGCP(p))
					}
				}
				bgPlain := strings.Join(bgParts, " ")
				switch {
				case mainPlain == "":
					return bgPlain, nil
				case bgPlain == "":
					return mainPlain, nil
				case bgFirst:
					return bgPlain + " " + mainPlain, nil
				default:
					return mainPlain + " " + bgPlain, nil
				}
			}
		}
		return decodePlainXML(xmlContent), nil
	}

	sort.Slice(leaves, func(a, b int) bool {
		return leaves[a].startByte < leaves[b].startByte
	})

	bgBounds := make(map[int][2]int)
	if markBGPrefix {
		for idx, sp := range leaves {
			if sp.isBG {
				innerPlain := xmlTagRe.ReplaceAllString(xmlContent[sp.innerStart:sp.innerEnd], "")
				innerDecoded := html.UnescapeString(innerPlain)
				if strings.TrimSpace(innerDecoded) != "" {
					if bnd, exists := bgBounds[sp.bgGroup]; exists {
						bnd[1] = idx
						bgBounds[sp.bgGroup] = bnd
					} else {
						bgBounds[sp.bgGroup] = [2]int{idx, idx}
					}
				}
			}
		}
	}

	var out string
	var tokens []timedToken
	lastEnd := ""
	cursor := 0

	for idx, sp := range leaves {
		if sp.startByte > cursor {
			gapPlain := xmlTagRe.ReplaceAllString(xmlContent[cursor:sp.startByte], "")
			gapDecoded := html.UnescapeString(gapPlain)
			if len(tokens) > 0 {
				prev := &tokens[len(tokens)-1]
				for _, r := range gapDecoded {
					if unicode.IsSpace(r) {
						prev.hasSpaceAfter = true
					}
					if isPhraseBreakPunct(r) || r == '.' {
						prev.hasBreakPunctAfter = true
					}
				}
			}
			out += gapDecoded
		}

		innerPlain := xmlTagRe.ReplaceAllString(xmlContent[sp.innerStart:sp.innerEnd], "")
		innerDecoded := html.UnescapeString(innerPlain)
		if len(tokens) > 0 && innerDecoded != "" {
			for _, r := range innerDecoded {
				if unicode.IsSpace(r) {
					tokens[len(tokens)-1].hasSpaceAfter = true
				}
				break
			}
		}

		displayText := innerDecoded
		if markBGPrefix && sp.isBG {
			if bnd, ok := bgBounds[sp.bgGroup]; ok {
				firstIdx, lastIdx := bnd[0], bnd[1]
				if idx == firstIdx {
					outTrimEnd := strings.TrimRightFunc(out, unicode.IsSpace)
					dispTrimStart := strings.TrimLeftFunc(displayText, unicode.IsSpace)
					switch {
					case strings.HasSuffix(out, "("):
						out = out[:len(out)-1]
						displayText = insertCPInLeadingParen("(" + dispTrimStart)
					case strings.HasSuffix(out, "（"):
						out = out[:len(out)-len("（")]
						displayText = insertCPInLeadingParen("（" + dispTrimStart)
					case strings.HasSuffix(outTrimEnd, "(") || strings.HasSuffix(outTrimEnd, "（"):
						displayText = insertCPInLeadingParen(displayText)
					case strings.HasPrefix(dispTrimStart, "(") || strings.HasPrefix(dispTrimStart, "（"):
						displayText = insertCPInLeadingParen(displayText)
					default:
						leadLen := len(displayText) - len(dispTrimStart)
						prefixed := insertCPInLeadingParen(dispTrimStart)
						displayText = displayText[:leadLen] + "(" + prefixed
					}
				}
				if idx == lastIdx {
					dispTrimEnd := strings.TrimRightFunc(displayText, unicode.IsSpace)
					closeInSelf := strings.HasSuffix(dispTrimEnd, ")") || strings.HasSuffix(dispTrimEnd, "）")
					nextSliceEnd := len(xmlContent)
					if idx+1 < len(leaves) {
						nextSliceEnd = leaves[idx+1].startByte
					}
					afterPlain := xmlTagRe.ReplaceAllString(xmlContent[sp.endByte:nextSliceEnd], "")
					afterDecoded := strings.TrimLeftFunc(html.UnescapeString(afterPlain), unicode.IsSpace)
					closeInAfter := strings.HasPrefix(afterDecoded, ")") || strings.HasPrefix(afterDecoded, "）")
					if !closeInSelf && !closeInAfter {
						trail := displayText[len(dispTrimEnd):]
						displayText = dispTrimEnd + ")" + trail
					}
				}
			}
		}

		bTag := formatWordTime(sp.beginSec)
		eTag := formatWordTime(sp.endSec)
		out += bTag + displayText
		lastEnd = eTag

		hasSpaceAfter := false
		if innerDecoded != "" {
			runes := []rune(innerDecoded)
			hasSpaceAfter = unicode.IsSpace(runes[len(runes)-1])
		}
		hasBreakPunctAfter := false
		if te := strings.TrimRightFunc(innerDecoded, unicode.IsSpace); te != "" {
			runes := []rune(te)
			lastR := runes[len(runes)-1]
			hasBreakPunctAfter = isPhraseBreakPunct(lastR) || lastR == '.'
		}

		tokens = append(tokens, timedToken{
			start:              sp.beginSec,
			end:                sp.endSec,
			text:               innerDecoded,
			isBG:               sp.isBG,
			hasSpaceAfter:      hasSpaceAfter,
			hasBreakPunctAfter: hasBreakPunctAfter,
		})
		cursor = sp.endByte
	}

	if cursor < len(xmlContent) {
		tailPlain := xmlTagRe.ReplaceAllString(xmlContent[cursor:], "")
		tailDecoded := html.UnescapeString(tailPlain)
		if len(tokens) > 0 {
			prev := &tokens[len(tokens)-1]
			for _, r := range tailDecoded {
				if unicode.IsSpace(r) {
					prev.hasSpaceAfter = true
				}
				if isPhraseBreakPunct(r) || r == '.' {
					prev.hasBreakPunctAfter = true
				}
			}
		}
		out += tailDecoded
	}

	collapsed := strings.TrimSpace(multiSpaceRe.ReplaceAllString(out, " "))
	if len(tokens) > 0 {
		return collapsed + lastEnd, tokens
	}
	return collapsed, tokens
}

type transPhrase struct {
	body string
	sep  string
}

func splitTranslationPhrases(text string) []transPhrase {
	chars := []rune(text)
	hasCJK := false
	for _, c := range chars {
		if isCJK(c) {
			hasCJK = true
			break
		}
	}
	var phrases []transPhrase
	var body []rune
	i := 0

	for i < len(chars) {
		c := chars[i]
		isCJKSpaBreak := false
		if hasCJK && unicode.IsSpace(c) {
			if c == '\u3000' {
				isCJKSpaBreak = true
			} else {
				spEnd := i
				for spEnd < len(chars) && unicode.IsSpace(chars[spEnd]) {
					spEnd++
				}
				spLen := spEnd - i
				prevCJK := false
				for k := len(body) - 1; k >= 0; k-- {
					if !unicode.IsSpace(body[k]) {
						prevCJK = isCJK(body[k])
						break
					}
				}
				nextCJK := spEnd < len(chars) && isCJK(chars[spEnd])
				isCJKSpaBreak = spLen >= 2 || (prevCJK && nextCJK)
			}
		}

		if isPhraseBreakPunct(c) || isCJKSpaBreak {
			var sep []rune
			for i < len(chars) && (isPhraseBreakPunct(chars[i]) || unicode.IsSpace(chars[i])) {
				sep = append(sep, chars[i])
				i++
			}
			bodyStr := string(body)
			if strings.TrimSpace(bodyStr) != "" {
				phrases = append(phrases, transPhrase{body: bodyStr, sep: string(sep)})
				body = body[:0]
			} else {
				body = append(body, sep...)
			}
		} else {
			body = append(body, c)
			i++
		}
	}

	if len(body) > 0 {
		bodyStr := string(body)
		if strings.TrimSpace(bodyStr) == "" && len(phrases) > 0 {
			phrases[len(phrases)-1].sep += bodyStr
		} else {
			phrases = append(phrases, transPhrase{body: bodyStr})
		}
	}
	return phrases
}

type transUnit struct {
	text   string
	weight float64
}

func tokenizeTranslationUnits(text string) []transUnit {
	chars := []rune(text)
	var units []transUnit
	var prefix []rune
	i := 0

	for i < len(chars) {
		c := chars[i]
		switch {
		case isOpenPunct(c):
			prefix = append(prefix, c)
			i++
		case isCJK(c):
			u := append([]rune(nil), prefix...)
			prefix = prefix[:0]
			u = append(u, c)
			i++
			for i < len(chars) && (isTrailPunct(chars[i]) || unicode.IsSpace(chars[i])) {
				u = append(u, chars[i])
				i++
			}
			units = append(units, transUnit{text: string(u), weight: 1.0})
		case isAlnum(c) || c == '\'' || c == '-':
			u := append([]rune(nil), prefix...)
			prefix = prefix[:0]
			var wordBody []rune
			for i < len(chars) && (isAlnum(chars[i]) || chars[i] == '\'' || chars[i] == '-') {
				u = append(u, chars[i])
				wordBody = append(wordBody, chars[i])
				i++
			}
			for i < len(chars) && (isTrailPunct(chars[i]) || unicode.IsSpace(chars[i])) {
				u = append(u, chars[i])
				i++
			}
			units = append(units, transUnit{text: string(u), weight: tokenWeight(string(wordBody))})
		default:
			if len(units) > 0 {
				units[len(units)-1].text += string(c)
			} else {
				prefix = append(prefix, c)
			}
			i++
		}
	}

	if len(prefix) > 0 {
		if len(units) > 0 {
			units[len(units)-1].text += string(prefix)
		} else {
			units = append(units, transUnit{text: string(prefix), weight: 1.0})
		}
	}
	return units
}

func estimateLatinSyllables(word string) float64 {
	syllables := 0
	prevVowel := false
	letterCount := 0
	var lastChar rune
	for _, c := range word {
		if isASCIIAlpha(c) {
			lc := unicode.ToLower(c)
			isV := lc == 'a' || lc == 'e' || lc == 'i' || lc == 'o' || lc == 'u' || lc == 'y'
			if isV && !prevVowel {
				syllables++
			}
			prevVowel = isV
			letterCount++
			lastChar = lc
		} else if c != '\'' && c != '-' {
			prevVowel = false
		}
	}
	if lastChar == 'e' && syllables > 1 && letterCount > 2 {
		syllables--
	}
	if syllables == 0 && letterCount > 0 {
		syllables = 1
	}
	return float64(syllables)
}

func tokenWeight(text string) float64 {
	cjkCount := 0
	alnumCount := 0
	for _, c := range text {
		if isCJK(c) {
			cjkCount++
		} else if isAlnum(c) {
			alnumCount++
		}
	}
	latinW := 0.0
	if alnumCount > 0 {
		syl := estimateLatinSyllables(text)
		rootW := math.Max(1.0, math.Sqrt(float64(alnumCount)))
		if syl > 0 {
			latinW = 0.65*syl + 0.35*rootW
		} else {
			latinW = rootW
		}
	}
	if cjkCount > 0 {
		return float64(cjkCount) + latinW
	}
	if latinW > 0 {
		return latinW
	}
	return 1.0
}

func isIntraLatinJoin(cur, nxt timedToken) bool {
	if cur.hasSpaceAfter || cur.hasBreakPunctAfter {
		return false
	}
	if (nxt.start - cur.end) >= 0.15 {
		return false
	}
	curHasLatin := false
	for _, c := range cur.text {
		if isCJK(c) {
			return false
		}
		if isAlnum(c) {
			curHasLatin = true
		}
	}
	nxtHasLatin := false
	for _, c := range nxt.text {
		if isCJK(c) {
			return false
		}
		if isAlnum(c) {
			nxtHasLatin = true
		}
	}
	return curHasLatin && nxtHasLatin
}

func computeTokenWeights(tokens []timedToken) []float64 {
	n := len(tokens)
	if n == 0 {
		return nil
	}
	textWeights := make([]float64, n)
	i := 0
	for i < n {
		j := i + 1
		for j < n && isIntraLatinJoin(tokens[j-1], tokens[j]) {
			j++
		}
		if j == i+1 {
			textWeights[i] = tokenWeight(tokens[i].text)
		} else {
			var combined strings.Builder
			groupDurs := make([]float64, j-i)
			sumD := 0.0
			for k := i; k < j; k++ {
				combined.WriteString(strings.TrimSpace(tokens[k].text))
				d := math.Max(0.04, tokens[k].end-tokens[k].start)
				groupDurs[k-i] = d
				sumD += d
			}
			wordW := tokenWeight(combined.String())
			if sumD < 1e-9 {
				sumD = 1e-9
			}
			for off, d := range groupDurs {
				textWeights[i+off] = wordW * (d / sumD)
			}
		}
		i = j
	}

	dampedDurs := make([]float64, n)
	sumTW := 0.0
	sumDD := 0.0
	for idx, tok := range tokens {
		dd := math.Pow(math.Max(0.02, tok.end-tok.start), 0.55)
		dampedDurs[idx] = dd
		sumTW += textWeights[idx]
		sumDD += dd
	}
	if sumTW < 1e-9 {
		sumTW = 1e-9
	}
	if sumDD < 1e-9 {
		sumDD = 1e-9
	}

	blended := make([]float64, n)
	for idx := 0; idx < n; idx++ {
		w := 0.55*(textWeights[idx]/sumTW) + 0.45*(dampedDurs[idx]/sumDD)
		if w < 1e-6 {
			w = 1e-6
		}
		blended[idx] = w
	}
	return blended
}

func boundarySplitBonus(tokens []timedToken, idx int) float64 {
	cur := tokens[idx]
	nxt := tokens[idx+1]
	if isIntraLatinJoin(cur, nxt) {
		return -1.5
	}
	gap := math.Max(0.0, nxt.start-cur.end)
	bonus := 0.0
	if cur.hasBreakPunctAfter {
		bonus += 0.35
	}
	if gap >= 0.08 {
		bonus += math.Min(0.65, gap*0.85)
	}
	return bonus
}

func dpSplitPhrases(phrases []transPhrase, tokens []timedToken, weights []float64) ([]int, bool) {
	m := len(phrases)
	n := len(tokens)
	if m <= 1 || n < m || n > 128 {
		return nil, false
	}

	phraseWeights := make([]float64, m)
	totalPW := 0.0
	for i, ph := range phrases {
		w := math.Max(1.0, tokenWeight(ph.body))
		phraseWeights[i] = w
		totalPW += w
	}
	if totalPW < 1e-9 {
		totalPW = 1e-9
	}

	phraseFrac := make([]float64, m)
	prefixPF := make([]float64, m+1)
	accP := 0.0
	for i, w := range phraseWeights {
		f := w / totalPW
		phraseFrac[i] = f
		accP += f
		prefixPF[i+1] = accP
	}

	totalTW := 0.0
	for _, w := range weights {
		totalTW += w
	}
	if totalTW < 1e-9 {
		totalTW = 1e-9
	}
	prefixTW := make([]float64, n+1)
	accT := 0.0
	for i, w := range weights {
		accT += w / totalTW
		prefixTW[i+1] = accT
	}

	splitBonuses := make([]float64, n-1)
	for i := 0; i < n-1; i++ {
		splitBonuses[i] = boundarySplitBonus(tokens, i)
	}

	inf := math.Inf(1)
	dp := make([][]float64, m+1)
	parent := make([][]int, m+1)
	for i := 0; i <= m; i++ {
		dp[i] = make([]float64, n+1)
		parent[i] = make([]int, n+1)
		for j := 0; j <= n; j++ {
			dp[i][j] = inf
		}
	}
	dp[0][0] = 0.0

	for seg := 1; seg <= m; seg++ {
		minEnd := seg
		maxEnd := n - (m - seg)
		targetSegF := phraseFrac[seg-1]
		targetCumF := prefixPF[seg]
		for end := minEnd; end <= maxEnd; end++ {
			minPrev := seg - 1
			maxPrev := end - 1
			splitTerm := 0.0
			if seg < m {
				splitTerm = -splitBonuses[end-1]
			}
			dCum := prefixTW[end] - targetCumF
			cumErr := dCum * dCum * 2.0
			for prev := minPrev; prev <= maxPrev; prev++ {
				prevCost := dp[seg-1][prev]
				if math.IsInf(prevCost, 0) {
					continue
				}
				dSeg := (prefixTW[end] - prefixTW[prev]) - targetSegF
				cost := prevCost + dSeg*dSeg*3.0 + cumErr + splitTerm
				if cost < dp[seg][end] {
					dp[seg][end] = cost
					parent[seg][end] = prev
				}
			}
		}
	}

	if math.IsInf(dp[m][n], 0) {
		return nil, false
	}
	ends := make([]int, m)
	cur := n
	for seg := m; seg >= 1; seg-- {
		ends[seg-1] = cur
		cur = parent[seg][cur]
	}
	return ends, true
}

type curveSeg struct {
	ns, ne, ts, te float64
}

func interpolateCurveTime(p float64, curve []curveSeg) float64 {
	if len(curve) == 0 {
		return 0.0
	}
	if p < 0 {
		p = 0
	}
	if p >= 1.0 {
		return curve[len(curve)-1].te
	}
	for _, seg := range curve {
		if p < seg.ne {
			span := math.Max(1e-9, seg.ne-seg.ns)
			ratio := (p - seg.ns) / span
			if ratio < 0 {
				ratio = 0
			} else if ratio > 1 {
				ratio = 1
			}
			dur := math.Max(0.0, seg.te-seg.ts)
			curved := ratio
			if dur > 0.8 {
				gamma := math.Min(1.45, 1.0+math.Min(0.45, (dur-0.8)*0.25))
				curved = math.Pow(ratio, gamma)
			}
			return seg.ts + curved*dur
		}
	}
	return curve[len(curve)-1].te
}

func mapPhraseToChunk(
	body, trailingSep string,
	chunk []timedToken,
	chunkWeights []float64,
	hasNextStart bool,
	nextChunkStart float64,
	prependCP bool,
	lastEmittedT *float64,
	out *strings.Builder,
) {
	units := tokenizeTranslationUnits(body)
	if len(units) == 0 || len(chunk) == 0 {
		if prependCP {
			out.WriteString(insertCPInLeadingParen(body))
		} else {
			out.WriteString(body)
		}
		out.WriteString(trailingSep)
		return
	}

	totalW := 0.0
	for _, w := range chunkWeights {
		totalW += w
	}
	if totalW < 1e-9 {
		totalW = 1e-9
	}

	curve := make([]curveSeg, len(chunk))
	accW := 0.0
	for i, tok := range chunk {
		ns := accW / totalW
		accW += chunkWeights[i]
		ne := accW / totalW
		curve[i] = curveSeg{ns: ns, ne: ne, ts: tok.start, te: math.Max(tok.start, tok.end)}
	}

	chunkEnd := math.Max(*lastEmittedT, chunk[len(chunk)-1].end)
	totalU := 0.0
	for _, u := range units {
		totalU += u.weight
	}
	if totalU < 1e-9 {
		totalU = 1e-9
	}

	unitStarts := make([]float64, len(units))
	accU := 0.0
	for i, u := range units {
		unitStarts[i] = accU / totalU
		accU += u.weight
	}

	snapTargets := make(map[int]float64)
	for k := 0; k < len(chunk)-1; k++ {
		gap := chunk[k+1].start - chunk[k].end
		if gap >= 0.25 {
			pGap := curve[k].ne
			bestU := -1
			bestDist := 0.0
			for uIdx := 1; uIdx < len(units); uIdx++ {
				dist := math.Abs(unitStarts[uIdx] - pGap)
				uFrac := units[uIdx].weight / totalU
				radius := math.Min(0.14, math.Max(0.05, uFrac*0.55))
				if dist <= radius && (bestU == -1 || dist < bestDist) {
					bestU = uIdx
					bestDist = dist
				}
			}
			if bestU != -1 {
				if _, exists := snapTargets[bestU]; !exists {
					snapTargets[bestU] = chunk[k+1].start
				}
			}
		}
	}

	for uIdx, u := range units {
		rawT, snapped := snapTargets[uIdx]
		if !snapped {
			rawT = interpolateCurveTime(unitStarts[uIdx], curve)
		}
		t := math.Min(chunkEnd, math.Max(*lastEmittedT, rawT))
		*lastEmittedT = t
		out.WriteString(formatWordTime(t))
		if prependCP && uIdx == 0 {
			out.WriteString(insertCPInLeadingParen(u.text))
		} else {
			out.WriteString(u.text)
		}
	}

	if trailingSep != "" {
		if hasNextStart && (nextChunkStart-chunkEnd) >= 0.05 {
			sepT := math.Max(*lastEmittedT, chunkEnd)
			*lastEmittedT = sepT
			out.WriteString(formatWordTime(sepT))
			out.WriteString(trailingSep)
		} else {
			out.WriteString(trailingSep)
		}
	}
}

func alignPlainToTokens(transText string, validTokens []timedToken, prependCP, emitFinalEnd bool) string {
	trimmed := strings.TrimSpace(transText)
	if trimmed == "" {
		return ""
	}
	if len(validTokens) == 0 {
		if prependCP {
			return formatBGCP(trimmed)
		}
		return trimmed
	}

	prepared := trimmed
	if prependCP {
		prepared = ensureBGParens(trimmed)
	}

	weights := computeTokenWeights(validTokens)
	phrases := splitTranslationPhrases(prepared)
	var out strings.Builder
	lastEmittedT := 0.0

	if ends, ok := dpSplitPhrases(phrases, validTokens, weights); ok {
		startIdx := 0
		for segIdx, ph := range phrases {
			endIdx := ends[segIdx]
			chunk := validTokens[startIdx:endIdx]
			chunkW := weights[startIdx:endIdx]
			hasNext := endIdx < len(validTokens)
			nextStart := 0.0
			if hasNext {
				nextStart = validTokens[endIdx].start
			}
			mapPhraseToChunk(ph.body, ph.sep, chunk, chunkW, hasNext, nextStart, prependCP && segIdx == 0, &lastEmittedT, &out)
			startIdx = endIdx
		}
	} else {
		mapPhraseToChunk(prepared, "", validTokens, weights, false, 0, prependCP, &lastEmittedT, &out)
	}

	if emitFinalEnd {
		finalEnd := math.Max(lastEmittedT, validTokens[len(validTokens)-1].end)
		out.WriteString(formatWordTime(finalEnd))
	}
	return out.String()
}

func alignTranslationXMLToTTML(transXML string, origTokens []timedToken) string {
	var validTokens []timedToken
	for _, t := range origTokens {
		if strings.TrimSpace(t.text) != "" && t.end >= t.start {
			validTokens = append(validTokens, t)
		}
	}

	transMainXML, transBGXMLs, transBGFirst := splitRoleSpans(transXML, "x-bg")
	transMainPlain := decodePlainXML(transMainXML)
	var bgParts []string
	for _, b := range transBGXMLs {
		if p := decodePlainXML(b); p != "" {
			bgParts = append(bgParts, p)
		}
	}
	transBGPlain := strings.Join(bgParts, " ")

	if len(validTokens) == 0 {
		if transBGPlain == "" {
			return transMainPlain
		}
		bgCP := formatBGCP(transBGPlain)
		if transMainPlain == "" {
			return bgCP
		}
		if transBGFirst {
			return bgCP + " " + transMainPlain
		}
		return transMainPlain + " " + bgCP
	}

	var origMain, origBG []timedToken
	for _, t := range validTokens {
		if t.isBG {
			origBG = append(origBG, t)
		} else {
			origMain = append(origMain, t)
		}
	}
	origBGFirst := validTokens[0].isBG

	if len(origMain) == 0 && len(origBG) > 0 {
		fullBG := transMainPlain
		if transBGPlain != "" && transMainPlain != "" {
			if transBGFirst {
				fullBG = transBGPlain + " " + transMainPlain
			} else {
				fullBG = transMainPlain + " " + transBGPlain
			}
		} else if transBGPlain != "" {
			fullBG = transBGPlain
		}
		return alignPlainToTokens(fullBG, origBG, true, true)
	}

	if len(origBG) == 0 {
		if transBGPlain != "" {
			if transMainPlain == "" {
				return alignPlainToTokens(transBGPlain, origMain, true, true)
			}
			var combined string
			if transBGFirst {
				combined = formatBGCP(transBGPlain) + " " + transMainPlain
			} else {
				combined = transMainPlain + " " + formatBGCP(transBGPlain)
			}
			return alignPlainToTokens(combined, origMain, false, true)
		}
		return alignPlainToTokens(transMainPlain, origMain, false, true)
	}

	bgFirst := origBGFirst
	if transBGPlain != "" {
		bgFirst = transBGFirst
	}
	if transBGPlain == "" && transMainPlain != "" {
		if mPart, bPart, ok := splitParenBG(transMainPlain, bgFirst); ok {
			transMainPlain = mPart
			transBGPlain = bPart
		}
	}

	if transBGPlain == "" {
		return alignPlainToTokens(transMainPlain, origMain, false, true)
	}
	if transMainPlain == "" {
		return alignPlainToTokens(transBGPlain, origBG, true, true)
	}

	mainStart := origMain[0].start
	mainEnd := origMain[len(origMain)-1].end
	bgStart := origBG[0].start
	bgEnd := origBG[len(origBG)-1].end

	if bgFirst {
		emitFirstEnd := (mainStart-bgEnd) >= 0.05 || mainStart < bgEnd
		bgAligned := alignPlainToTokens(transBGPlain, origBG, true, emitFirstEnd)
		mainAligned := alignPlainToTokens(transMainPlain, origMain, false, true)
		return bgAligned + " " + mainAligned
	}
	emitFirstEnd := (bgStart-mainEnd) >= 0.05 || bgStart < mainEnd
	mainAligned := alignPlainToTokens(transMainPlain, origMain, false, emitFirstEnd)
	bgAligned := alignPlainToTokens(transBGPlain, origBG, true, true)
	return mainAligned + " " + bgAligned
}

func ParseTTMLToEnhancedLRC(ttml, targetLang string, noTrans bool, offsetSec float64) string {
	sfLang := strings.ToLower(strings.TrimSpace(targetLang))
	if sfLang == "" {
		sfLang = "cn"
	}
	targetPrefix := lyricTargetPrefixFor(sfLang)
	isHant := sfLang == "tw" || sfLang == "hk" || sfLang == "mo"
	isCN := sfLang == "cn"

	matchLang := func(langVal string) bool {
		if isHant {
			return strings.Contains(langVal, "hant") || langVal == "zh-tw" || langVal == "zh-hk" || langVal == "zh-mo"
		}
		if isCN {
			return strings.Contains(langVal, "hans") || langVal == "zh-cn" || langVal == "zh"
		}
		return strings.HasPrefix(langVal, targetPrefix)
	}

	transScope := ""
	anyScope := ""

	for _, caps := range transDivAnyRe.FindAllStringSubmatch(ttml, -1) {
		blockXML := caps[0]
		blockContent := caps[1]
		langMatch := langAttrRe.FindStringSubmatch(blockXML)
		if len(langMatch) < 2 {
			if anyScope == "" {
				anyScope = blockContent
			}
			continue
		}
		if matchLang(strings.ToLower(langMatch[1])) {
			transScope = blockContent
			break
		}
	}

	if transScope == "" {
		if oldCaps := transOldScopeRe.FindStringSubmatch(ttml); len(oldCaps) >= 2 {
			for _, caps := range transOldNodeRe.FindAllStringSubmatch(oldCaps[1], -1) {
				nodeXML := caps[0]
				nodeContent := caps[1]
				langMatch := langAttrRe.FindStringSubmatch(nodeXML)
				if len(langMatch) < 2 {
					if anyScope == "" {
						anyScope = nodeContent
					}
					continue
				}
				if matchLang(strings.ToLower(langMatch[1])) {
					transScope = nodeContent
					break
				}
			}
		}
	}

	if transScope == "" {
		transScope = anyScope
	}

	isReplacement := false
	if transScope != "" && strings.Contains(ttml, `type="replacement"`) {
		runes := []rune(transScope)
		if len(runes) > 50 {
			runes = runes[:50]
		}
		replPat := `(?is)<translation[^>]*type="replacement"[^>]*>.*?` + regexp.QuoteMeta(string(runes))
		if re, err := regexp.Compile(replPat); err == nil && re.MatchString(ttml) {
			isReplacement = true
		}
	}

	mainStep1 := transDivAnyRe.ReplaceAllString(ttml, "")
	mainTTML := transOldScopeRe.ReplaceAllString(mainStep1, "")

	var lines []string
	var ttmlTransNodes []string
	for _, cap := range pPatternRe.FindAllStringSubmatch(mainTTML, -1) {
		attrs := cap[1]
		content := cap[2]

		var lineBeginSec, lineEndSec float64
		var hasLineBegin, hasLineEnd bool
		timestamp := ""
		if bm := beginAttrRe.FindStringSubmatch(attrs); len(bm) >= 2 {
			timestamp = convertTimeWithOffset(bm[1], offsetSec)
			if v, ok := parseTimeSeconds(bm[1]); ok {
				lineBeginSec = math.Max(0, v+offsetSec)
				hasLineBegin = true
			}
		}
		if em := endAttrRe.FindStringSubmatch(attrs); len(em) >= 2 {
			if v, ok := parseTimeSeconds(em[1]); ok {
				lineEndSec = math.Max(0, v+offsetSec)
				hasLineEnd = true
			}
		}

		cleanedContent, inlineTransList, _ := splitRoleSpans(content, "x-translation")
		content = cleanedContent
		transRawXML := strings.Join(inlineTransList, " ")

		originalText, origTokens := extractTTMLLine(content, true, offsetSec)

		if !noTrans && strings.TrimSpace(transRawXML) == "" && transScope != "" {
			if km := itunesKeyRe.FindStringSubmatch(attrs); len(km) >= 2 {
				itunesKey := km[1]
				needleA := `itunes:key="` + itunesKey + `"`
				needleB := `for="` + itunesKey + `"`
				idx := strings.Index(transScope, needleA)
				if idx == -1 {
					idx = strings.Index(transScope, needleB)
				}
				if idx != -1 {
					if gtRel := strings.IndexByte(transScope[idx:], '>'); gtRel != -1 {
						rest := transScope[idx+gtRel+1:]
						pEnd := strings.Index(rest, "</p>")
						tEnd := strings.Index(rest, "</text>")
						eIdx := -1
						switch {
						case pEnd != -1 && tEnd != -1:
							if pEnd < tEnd {
								eIdx = pEnd
							} else {
								eIdx = tEnd
							}
						case pEnd != -1:
							eIdx = pEnd
						case tEnd != -1:
							eIdx = tEnd
						}
						if eIdx != -1 {
							transRawXML = rest[:eIdx]
						}
					}
				}
			}
		}

		transText := ""
		if !noTrans && strings.TrimSpace(transRawXML) != "" {
			tText, tToks := extractTTMLLine(transRawXML, true, offsetSec)
			if len(tToks) > 0 || len(origTokens) == 0 {
				transText = tText
			} else {
				transText = alignTranslationXMLToTTML(transRawXML, origTokens)
			}
			if hasLineBegin {
				effEnd := lineEndSec
				if !hasLineEnd && len(origTokens) > 0 {
					effEnd = origTokens[len(origTokens)-1].end
					hasLineEnd = true
				}
				if node := buildTimedTranslationTTMLNode(transRawXML, origTokens, lineBeginSec, effEnd, hasLineEnd); node != "" {
					ttmlTransNodes = append(ttmlTransNodes, node)
				}
			}
		}

		if !noTrans && isReplacement && transText != "" {
			lines = append(lines, timestamp+transText)
		} else {
			if originalText != "" {
				lines = append(lines, timestamp+originalText)
			}
			if !noTrans && transText != "" {
				lines = append(lines, timestamp+transText)
			}
		}
	}

	resultText := strings.Join(lines, "\n")
	if !noTrans && len(ttmlTransNodes) > 0 {
		if resultText != "" {
			resultText += "\n"
		}
		resultText += "<div ttm:role=\"x-translation\">\n" + strings.Join(ttmlTransNodes, "\n") + "\n</div>"
	}
	return resultText
}

func StripWordTimestamps(enhanced string) string {
	if enhanced == "" {
		return ""
	}
	var out []string
	for _, line := range strings.Split(enhanced, "\n") {
		cleaned := wordTSRe.ReplaceAllString(line, "")
		cleaned = strings.TrimSpace(multiSpaceRe.ReplaceAllString(cleaned, " "))
		if cleaned != "" {
			out = append(out, cleaned)
		}
	}
	return strings.Join(out, "\n")
}

var (
	creditKeySet = map[string]struct{}{
		"作词": {}, "作詞": {}, "词": {}, "詞": {}, "填词": {}, "填詞": {}, "作曲": {}, "曲": {}, "编曲": {}, "編曲": {},
		"词曲": {}, "詞曲": {}, "译词": {}, "譯詞": {}, "翻译": {}, "翻譯": {}, "歌词": {}, "歌詞": {}, "改编": {}, "改編": {},
		"制作人": {}, "製作人": {}, "制作": {}, "製作": {}, "联合制作人": {}, "执行制作人": {}, "配唱制作人": {}, "人声制作人": {},
		"监制": {}, "監製": {}, "总监制": {}, "總監製": {}, "出品": {}, "出品人": {}, "出品方": {}, "统筹": {}, "統籌": {},
		"企划": {}, "企劃": {}, "策划": {}, "策劃": {}, "文案": {}, "宣发": {}, "宣發": {}, "宣传": {}, "宣傳": {},
		"推广": {}, "推廣": {}, "发行": {}, "發行": {}, "发行方": {}, "發行方": {}, "版权": {}, "版權": {}, "版权方": {}, "版權方": {},
		"唱片公司": {}, "厂牌": {}, "廠牌": {}, "封面": {}, "封面设计": {}, "视觉": {}, "視覺": {}, "鸣谢": {}, "鳴謝": {}, "特别鸣谢": {},
		"演唱": {}, "原唱": {}, "翻唱": {}, "主唱": {}, "歌手": {}, "艺人": {}, "藝人": {}, "歌曲": {}, "歌名": {}, "歌曲名": {}, "专辑": {}, "專輯": {},
		"乐队": {}, "樂隊": {}, "乐团": {}, "樂團": {}, "演奏": {}, "指挥": {}, "指揮": {}, "独奏": {}, "獨奏": {}, "合奏": {}, "合唱": {},
		"和声": {}, "和聲": {}, "和音": {}, "合声": {}, "合聲": {}, "合音": {}, "伴唱": {}, "和声编写": {}, "和聲編寫": {}, "和声设计": {},
		"人声": {}, "人聲": {}, "声乐指导": {}, "配唱": {}, "吉他": {}, "木吉他": {}, "电吉他": {}, "箱琴": {}, "贝斯": {}, "貝斯": {},
		"鼓": {}, "架子鼓": {}, "爵士鼓": {}, "打击乐": {}, "打擊樂": {}, "钢琴": {}, "鋼琴": {}, "键盘": {}, "鍵盤": {}, "合成器": {},
		"弦乐": {}, "弦樂": {}, "弦乐编写": {}, "弦樂編寫": {}, "弦乐监制": {}, "弦乐团": {}, "弦樂團": {},
		"小提琴": {}, "中提琴": {}, "大提琴": {}, "低音提琴": {}, "管弦乐": {}, "管乐": {}, "管樂": {}, "萨克斯": {}, "小号": {}, "长笛": {},
		"录音": {}, "錄音": {}, "录音师": {}, "錄音師": {}, "录音室": {}, "錄音室": {}, "录音棚": {}, "錄音棚": {},
		"人声录音": {}, "人声录音师": {}, "人声录音室": {}, "乐器录音": {},
		"混音": {}, "混音师": {}, "混音師": {}, "混音室": {}, "混音棚": {}, "缩混": {}, "縮混": {}, "分轨混音": {},
		"母带": {}, "母帶": {}, "母带师": {}, "母帶師": {}, "母带处理": {}, "母帶處理": {}, "母带工程": {}, "母带工程师": {},
		"母带后期": {}, "母带制作": {}, "母带室": {}, "母带棚": {},
		"后期": {}, "後期": {}, "音频编辑": {}, "音頻編輯": {}, "人声编辑": {}, "修音": {}, "调音": {}, "贴唱": {},
		"校对": {}, "校對": {}, "时间轴": {}, "時間軸": {}, "打轴": {}, "打軸": {},
		"op": {}, "sp": {}, "isrc": {}, "pgm": {}, "midi": {}, "by": {}, "a&r": {}, "bgm": {},
		"lyric": {}, "lyrics": {}, "lyrics by": {}, "lyricist": {}, "composer": {}, "composed by": {},
		"arranger": {}, "arranged by": {}, "arrangement": {}, "music": {}, "music by": {},
		"written by": {}, "writer": {}, "producer": {}, "produced by": {}, "executive producer": {}, "co-producer": {},
		"vocal": {}, "vocals": {}, "backing vocals": {}, "guitar": {}, "bass": {}, "drums": {}, "piano": {}, "keyboard": {}, "keyboards": {}, "strings": {},
		"mixing": {}, "mixed by": {}, "mix": {}, "mastering": {}, "mastered by": {}, "master": {},
		"recording": {}, "recorded by": {}, "studio": {}, "engineer": {}, "recording engineer": {}, "mixing engineer": {}, "mastering engineer": {},
		"publisher": {}, "label": {}, "copyright": {}, "artist": {}, "singer": {}, "title": {}, "album": {}, "translator": {}, "translation": {},
	}
	creditZhSuffixes = []string{
		"统筹", "統籌", "制作人", "製作人", "制作", "製作", "监制", "監製", "总监", "總監",
		"策划", "策劃", "企划", "企劃", "出品", "出品人", "出品方", "发行", "發行", "发行方", "發行方",
		"版权", "版權", "版权方", "版權方", "宣发", "宣發", "宣传", "宣傳", "推广", "推廣",
		"营销", "營銷", "运营", "運營", "设计", "設計", "摄影", "攝影",
		"录制", "錄製", "录音", "錄音", "录音师", "錄音師", "录音室", "錄音室", "录音棚", "錄音棚",
		"混音", "混音师", "混音師", "混音室", "混音棚", "缩混", "縮混",
		"母带", "母帶", "母带师", "母帶師", "后期", "後期", "工程师", "工程師", "工程",
		"编写", "編寫", "编排", "編排", "编曲", "編曲", "编程", "編程",
		"作词", "作詞", "作曲", "填词", "填詞", "配唱", "和声", "和聲", "合声", "合聲",
		"伴唱", "人声", "人聲", "编辑", "編輯", "处理", "處理", "指导", "指導", "顾问", "顧問",
		"助理", "团队", "團隊", "公司", "工作室", "厂牌", "廠牌",
		"吉他", "贝斯", "貝斯", "钢琴", "鋼琴", "键盘", "鍵盤", "合成器",
		"弦乐", "弦樂", "管乐", "管樂", "打击乐", "打擊樂", "提琴",
		"乐团", "樂團", "乐队", "樂隊", "乐手", "樂手", "演奏", "独奏", "獨奏", "合奏", "合唱", "指挥", "指揮",
		"校对", "校對", "翻译", "翻譯", "打轴", "打軸", "时间轴", "時間軸", "鸣谢", "鳴謝",
		"作者", "演唱", "主唱", "主创", "主創",
	}
	creditEnTokens = map[string]struct{}{
		"lyric": {}, "lyrics": {}, "lyricist": {}, "composer": {}, "composed": {}, "arranger": {}, "arranged": {}, "arrangement": {},
		"music": {}, "written": {}, "writer": {}, "songwriter": {}, "producer": {}, "produced": {}, "production": {},
		"executive": {}, "co": {}, "coordinator": {}, "coordination": {}, "director": {}, "manager": {}, "supervisor": {},
		"assistant": {}, "associate": {}, "associated": {}, "performer": {}, "performance": {}, "personnel": {},
		"vocal": {}, "vocals": {}, "vocalist": {}, "lead": {}, "backing": {}, "background": {}, "choir": {},
		"guitar": {}, "acoustic": {}, "electric": {}, "bass": {}, "drum": {}, "drums": {}, "drummer": {}, "percussion": {},
		"piano": {}, "keyboard": {}, "keyboards": {}, "synth": {}, "synthesizer": {}, "strings": {}, "violin": {}, "viola": {}, "cello": {},
		"orchestra": {}, "conductor": {}, "programming": {}, "programmer": {}, "midi": {}, "pgm": {},
		"mix": {}, "mixer": {}, "mixing": {}, "mixed": {}, "master": {}, "mastering": {}, "mastered": {},
		"record": {}, "recording": {}, "recorded": {}, "studio": {}, "engineer": {}, "engineering": {},
		"audio": {}, "sound": {}, "edit": {}, "editor": {}, "editing": {},
		"publisher": {}, "publishing": {}, "label": {}, "records": {}, "company": {}, "copyright": {},
		"artist": {}, "singer": {}, "title": {}, "album": {}, "translator": {}, "translation": {},
		"design": {}, "artwork": {}, "cover": {}, "photography": {}, "marketing": {}, "promotion": {}, "distribution": {},
		"a&r": {}, "op": {}, "sp": {}, "isrc": {}, "by": {}, "of": {}, "and": {},
	}
)

func isSingleCreditKey(s string) bool {
	if _, ok := creditKeySet[s]; ok {
		return true
	}
	runes := []rune(s)
	hasCJK := false
	allASCII := true
	for _, r := range runes {
		if isCJK(r) {
			hasCJK = true
		}
		if r > 127 {
			allASCII = false
		}
	}
	if len(runes) <= 16 && hasCJK {
		for _, suf := range creditZhSuffixes {
			if strings.HasSuffix(s, suf) {
				return true
			}
		}
	}
	if len(runes) <= 40 && allASCII {
		words := strings.FieldsFunc(s, func(r rune) bool {
			return unicode.IsSpace(r) || r == '-'
		})
		if len(words) > 0 {
			allValid := true
			hasContent := false
			for _, w := range words {
				if _, ok := creditEnTokens[w]; !ok {
					allValid = false
					break
				}
				if w != "by" && w != "of" && w != "and" && w != "co" {
					hasContent = true
				}
			}
			if allValid && hasContent {
				return true
			}
		}
	}
	return false
}

func isNeteaseCreditKey(key string) bool {
	normalized := strings.ToLower(strings.TrimSpace(key))
	if normalized == "" {
		return false
	}
	if isSingleCreditKey(normalized) {
		return true
	}
	parts := strings.FieldsFunc(normalized, func(r rune) bool {
		switch r {
		case '/', '／', '、', '&', '+', '·', ',', '，':
			return true
		}
		return false
	})
	if len(parts) <= 1 {
		return false
	}
	for _, p := range parts {
		p = strings.TrimSpace(p)
		if p == "" || !isSingleCreditKey(p) {
			return false
		}
	}
	return true
}

func isPlaceholderLine(line string) bool {
	trimmed := strings.TrimSpace(line)
	if trimmed == "" || lrcMetaTagRe.MatchString(trimmed) {
		return true
	}
	if strings.HasPrefix(trimmed, "{") && strings.HasSuffix(trimmed, "}") && strings.Contains(trimmed, `"c"`) {
		return true
	}
	withoutLineTS := neteaseTSRe.ReplaceAllString(trimmed, "")
	withoutWordTS := wordTSRe.ReplaceAllString(withoutLineTS, "")
	content := strings.TrimSpace(withoutWordTS)
	if content == "" {
		return true
	}
	hasAlphaOrCJK := false
	for _, c := range content {
		if isAlnum(c) || isCJK(c) {
			hasAlphaOrCJK = true
			break
		}
	}
	if !hasAlphaOrCJK {
		return true
	}

	lower := strings.ToLower(content)
	switch lower {
	case "纯音乐", "純音樂", "instrumental", "no lyrics":
		return true
	}
	placeholderContains := []string{
		"纯音乐，请欣赏", "纯音乐,请欣赏", "纯音乐 请欣赏",
		"純音樂，請欣賞", "純音樂,請欣賞", "純音樂 請欣賞",
		"此歌曲为没有填词的纯音乐", "此歌曲為沒有填詞的純音樂",
		"该歌曲为纯音乐", "该歌曲暂未收录歌词",
		"暂无歌词", "暫無歌詞", "无歌词", "無歌詞",
		"未经著作权人书面许可", "未經著作權人書面許可",
	}
	for _, p := range placeholderContains {
		if strings.Contains(lower, p) {
			return true
		}
	}

	if idx := strings.IndexAny(content, ":："); idx != -1 {
		if isNeteaseCreditKey(content[:idx]) {
			return true
		}
	}
	prefixCredits := []string{
		"作词 ", "作詞 ", "作曲 ", "编曲 ", "編曲 ", "制作人 ", "製作人 ",
		"lyrics by ", "composed by ", "written by ", "arranged by ",
		"produced by ", "mixed by ", "mastered by ", "music by ", "recorded by ",
	}
	for _, p := range prefixCredits {
		if strings.HasPrefix(lower, p) {
			return true
		}
	}
	return false
}

func countActualLyricLines(lrc string) int {
	count := 0
	seenTS := make(map[int64]struct{})
	for _, line := range strings.Split(lrc, "\n") {
		if isPlaceholderLine(line) {
			continue
		}
		trimmed := strings.TrimSpace(line)
		if caps := lrcLineRe.FindStringSubmatch(trimmed); len(caps) >= 3 {
			m, _ := strconv.ParseInt(caps[1], 10, 64)
			s, _ := strconv.ParseInt(caps[2], 10, 64)
			msRaw := "00"
			if len(caps) >= 4 && caps[3] != "" {
				msRaw = caps[3]
			}
			for len(msRaw) < 3 {
				msRaw += "0"
			}
			ms, _ := strconv.ParseInt(msRaw[:3], 10, 64)
			timeMS := m*60000 + s*1000 + ms
			if _, dup := seenTS[timeMS]; !dup {
				seenTS[timeMS] = struct{}{}
				count++
			}
		} else {
			count++
		}
	}
	return count
}

func FilterValidLyrics(raw string) string {
	var cleanBuf strings.Builder
	cleanBuf.Grow(len(raw))
	for _, r := range raw {
		switch r {
		case '\r', '\uFEFF', '\u200B', '\u200C', '\u200D', '\u2060':
			continue
		default:
			cleanBuf.WriteRune(r)
		}
	}
	var kept []string
	for _, line := range strings.Split(cleanBuf.String(), "\n") {
		l := strings.TrimSpace(line)
		if l == "" {
			continue
		}
		if lrcMetaTagRe.MatchString(l) {
			kept = append(kept, l)
			continue
		}
		withoutLineTS := neteaseTSRe.ReplaceAllString(l, "")
		withoutWordTS := wordTSRe.ReplaceAllString(withoutLineTS, "")
		if strings.TrimSpace(withoutWordTS) != "" {
			kept = append(kept, l)
		}
	}
	merged := strings.Join(kept, "\n")
	if merged == "" || countActualLyricLines(merged) <= 5 {
		return ""
	}
	return merged
}