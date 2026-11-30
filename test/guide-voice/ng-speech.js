/* NewGen speech (guide/ng-speech.js): a pronunciation lexicon that runs before any synthesis.
 *
 * The text on screen stays as written. Only the text sent to the voice is rewritten, so "OLED" is shown as OLED
 * and said as "oh-led", "2,400+ Hz" is said as "two thousand four hundred plus hertz", and "RGBMCY" is said as
 * "red, green, blue, magenta, cyan, yellow".
 *
 *   NGSpeech.prepare(text, packs?)     the spoken form (core rules, then the packs named, in order)
 *   NGSpeech.pack(id, rules)           register or replace a page pack: rules are [RegExp, string | function] pairs
 *   NGSpeech.words(n)                  integer to English words
 *
 * Rules run top to bottom. Numbers with units are handled first so "2,400+ Hz" keeps its meaning.
 */
(function (root) {
  'use strict';
  if (root.NGSpeech) return;

  const ONES = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'];
  const TENS = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety'];
  function under1000(n) {
    const out = [], h = Math.floor(n / 100), r = n % 100;
    if (h) out.push(ONES[h] + ' hundred');
    if (r) out.push(r < 20 ? ONES[r] : TENS[Math.floor(r / 10)] + (r % 10 ? '-' + ONES[r % 10] : ''));
    return out.join(' ');
  }
  function words(n) {
    if (n === 0) return 'zero';
    if (n >= 1e9) return String(n);
    const out = [], th = Math.floor(n / 1000), r = n % 1000;
    if (th) out.push(under1000(th) + ' thousand');
    if (r) out.push(under1000(r));
    return out.join(' ');
  }
  // "2,400" -> "two thousand four hundred"; "2.3" -> "two point three"; a trailing + becomes "plus"
  function numberWords(raw, plus) {
    const clean = raw.replace(/,/g, '');
    const [int, frac] = clean.split('.');
    let s = words(parseInt(int, 10));
    if (frac) s += ' point ' + frac.split('').map((d) => ONES[+d]).join(' ');
    return s + (plus ? ' plus' : '');
  }
  const NUM = '(\\d{1,3}(?:,\\d{3})+|\\d+)(\\.\\d+)?';

  // Core rules: units, symbols and tech terms. Packs run after these, so a page can refine any of them.
  const CORE = [
    [/™|®|†/g, ''],                              // ™ ® and dagger footnote marks
    [/\s*·\s*/g, ', '],                                    // middle dot separator
    [/×/g, ' by '],                                        // ×
    [/±/g, 'plus or minus '],                              // ±
    [/’/g, "'"],
    // tech terms first, so their digits and letters are not read as plain numbers
    [/\bOLED\b/g, 'oh-led'],
    [/\bRGBMCY\b/g, 'red, green, blue, magenta, cyan, yellow'],
    [/\bRGB\b/g, 'red, green, blue'],
    [/\bCRT-VR\b/g, 'C R T V R'],
    [/\bCRT\b/g, 'C R T'],
    [/\bVR\b/g, 'V R'],
    [/\bQDs\b/g, 'quantum dots'],
    [/\bQD\b/g, 'quantum dot'],
    [/\bDCI-P3\b/g, 'D C I P three'],
    [/\bMAFR\b/g, 'M A F R'],
    [/\bTRL\b/g, 'T R L'],
    [/\bXCD-LED\b/g, 'X C D LED'],
    [/\bTrinitron\b/g, 'trin-i-tron'],
    [/\bZEISS\b/g, 'Zeiss'],
    [/\bPuretone\b/gi, 'pure tone'],
    [/\bGaze-Cone\b/g, 'gaze cone'],
    [/\bMotion-Adaptive\b/g, 'motion adaptive'],
    [/\bPPI\b/g, 'pixels per inch'],
    // ranges, with and without units: "2–10 kV", "2–3"
    [new RegExp(NUM + '\\u2013' + NUM + '\\s?kV', 'g'), (m, a, af, b, bf) => numberWords(a + (af || '')) + ' to ' + numberWords(b + (bf || '')) + ' kilovolts'],
    [new RegExp(NUM + '\\u2013' + NUM, 'g'), (m, a, af, b, bf) => numberWords(a + (af || '')) + ' to ' + numberWords(b + (bf || ''))],
    // numbers with units. Each captures an optional + so "2,400+ Hz" keeps its plus.
    [new RegExp(NUM + '(\\+?)\\s?kHz', 'g'), (m, i, f, plus) => numberWords(i + (f || ''), !!plus) + ' kilohertz'],
    [new RegExp(NUM + '(\\+?)\\s?Hz', 'g'), (m, i, f, plus) => numberWords(i + (f || ''), !!plus) + ' hertz'],
    [new RegExp(NUM + '(\\+?)\\s?kV', 'g'), (m, i, f, plus) => numberWords(i + (f || ''), !!plus) + ' kilovolts'],
    [new RegExp(NUM + '(\\+?)\\s?nits', 'g'), (m, i, f, plus) => numberWords(i + (f || ''), !!plus) + ' nits'],
    [new RegExp(NUM + '(\\+?)\\s?pixels per inch', 'g'), (m, i, f, plus) => numberWords(i + (f || ''), !!plus) + ' pixels per inch'],
    [new RegExp(NUM + '(\\+?)\\s?%', 'g'), (m, i, f, plus) => numberWords(i + (f || ''), !!plus) + ' percent'],
    [new RegExp(NUM + '(\\+?)\\s?°', 'g'), (m, i, f, plus) => numberWords(i + (f || ''), !!plus) + ' degrees'],
    [new RegExp(NUM + 'p\\b', 'g'), (m, i, f) => numberWords(i + (f || '')) + ' p'],        // 480p
    // plain numbers
    [new RegExp(NUM + '(\\+?)', 'g'), (m, i, f, plus) => numberWords(i + (f || ''), !!plus)],
    [/\s{2,}/g, ' '],
  ];

  const packs = new Map();
  function pack(id, rules) { packs.set(id, rules || []); return rules ? rules.length : 0; }
  function prepare(text, use) {
    let s = String(text || '');
    const apply = (rules) => { rules.forEach(([re, rep]) => { s = s.replace(re, rep); }); };
    apply(CORE);
    (use || []).forEach((id) => { if (packs.has(id)) apply(packs.get(id)); });
    return s.trim();
  }

  root.NGSpeech = { version: 1, prepare, pack, words, core: () => CORE.length };
})(typeof window !== 'undefined' ? window : globalThis);
