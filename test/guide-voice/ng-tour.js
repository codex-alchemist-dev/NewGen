/* NewGen guided tour (guide/ng-tour.js): a pre-generated, keynote-paced explanation of the CRT-VR page.
 * Not live AI. Every line is canon from the CRT-VR article and blueprint (see guide/tour-script.txt).
 *
 * The guide speaks in a dialogue box that drips out of the dot and drains back. The text types on in step with the
 * voice. Voice is optional and free, in the browser, and off until the viewer presses Play:
 *   1. Kokoro-82M through kokoro-js, loaded lazily on the first Play (captions sync to the audio clock)
 *   2. the browser's speechSynthesis (captions sync to its word boundaries, or a timer)
 *   3. captions only
 * Mute keeps the timing and silences the voice.
 *
 *   NGTour.play()    start (the Play press is also the audio gesture)
 *   NGTour.stop()    stop and hand control back
 *   NGTour.mute(bool) / NGTour.muted()
 *   NGTour.state()   { playing, beat, total, voice: 'kokoro'|'speech'|'captions'|null, muted }
 *   NGTour.script()  narration as plain text
 *
 * Targets are text on the CRT-VR page. A beat whose target is missing is skipped with a warning, never guessed.
 */
(function (root) {
  'use strict';
  if (root.NGTour) return;

  const KOKORO_URL = './vendor/kokoro.web.js'; // self-hosted bundle of kokoro-js 1.2.0 (see vendor/) // same loader as ai-bench (plain ESM import, no /+esm bundle)
  const KOKORO_ID = 'onnx-community/Kokoro-82M-v1.0-ONNX';
  const VOICE = 'af_heart';
  const CHAR_MS = 34;   // typewriter pace when there is no audio clock
  const TYPE_FIRST = 6; // characters visible at once, so the text is legible within about 150 ms

  const TOUR = {
    title: 'CRT-VR, in one tour',
    beats: [
      { caption: 'Look anywhere. It’s already there.', target: { text: 'Look anywhere' }, mode: 'highlight', face: 'curious' },
      { caption: 'The fastest display technology in the world. OLED is still catching up.', target: { text: 'The fastest display technology in the world' }, mode: 'box', face: 'excited' },
      { caption: 'A grid panel draws every pixel at full cost, every frame. CRT-VR’s scan spends its time where you look.', target: { text: 'A grid panel draws every pixel' }, mode: 'arrow', face: 'curious' },
      { caption: 'Where you look, full detail. Around it, interlaced. At the edge, low resolution, never interlaced.', target: { text: 'Edge · low res, never interlaced' }, mode: 'highlight' },
      { caption: 'Gaze-Cone optics stay uniformly sharp across the ±50° cone your eye can rotate through. A Periphery Ring carries the view out to 160° per eye.', target: { text: 'Gaze-Cone' }, mode: 'box', face: 'happy' },
      { caption: 'During fast motion the whole screen drops to stage-3 foveation for speed, then snaps back as the motion settles. Design targets: 2,400+ Hz to 3,000+ Hz.', target: { text: 'Motion-Adaptive Foveated Rendering' }, mode: 'highlight', face: 'excited' },
      { caption: 'Three primaries draw a triangle. Six draw the eye.', target: { text: 'Three primaries draw a triangle' }, mode: 'box' },
      { caption: 'Puretone: each colour is rendered with the closest pure tone, or the fewest tones that hit it exactly.', target: { text: 'Puretone™' }, mode: 'highlight', face: 'happy' },
      { caption: 'One gun per eye. Six converged beams. Each lands only on its own primary.', target: { text: 'Six beams' }, mode: 'arrow' },
      { caption: 'Sixty years of Sony, in every beam. The Chromatron focused the beam. The Trinitron converged it. The Watchman turned the tube on its side.', target: { text: 'Sixty years of Sony' }, mode: 'highlight', face: 'happy' },
      { caption: 'TRL 2–3 · Design study. Nothing here is built yet. All figures are design targets. Direction: Francis Robledo.', target: { text: 'Nothing here is built yet' }, mode: 'box', face: 'neutral' },
    ],
  };

  let playing = false, beat = -1, muted = false, voice = null, kokoro = null, kokoroLoading = null, kokoroError = '', voiceEl = null, openUrlOverride = null;
  let box = null, text = null, nameEl = null, muteBtn = null, playBtn = null, nodTimer = 0;
  let timers = [], stopFn = null;

  /* ---------- the dialogue box ---------- */
  function boxEl() {
    if (box && box.isConnected) return box;
    box = document.createElement('div');
    box.id = 'ngtour-box';
    box.setAttribute('role', 'region');
    box.setAttribute('aria-label', 'Guide narration');
    box.hidden = true;
    box.style.cssText = 'position:absolute;left:0;top:0;width:min(300px,calc(100% - 24px));padding:12px 14px;border-radius:18px;background:rgba(8,10,16,.92);color:#e9eef8;font:15px/1.45 system-ui,sans-serif;pointer-events:auto;z-index:8;border:1px solid rgba(255,255,255,.14);box-sizing:border-box';
    box.innerHTML = '<div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:6px"><b data-name style="font-size:13px;letter-spacing:.02em"></b><span data-voice style="font-size:11px;opacity:.7;margin-right:auto;margin-left:8px"></span><span style="display:flex;gap:6px"><button type="button" data-play style="font:inherit;color:inherit;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.2);border-radius:999px;padding:3px 10px;cursor:pointer">Play</button><button type="button" data-mute aria-pressed="false" style="font:inherit;color:inherit;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.2);border-radius:999px;padding:3px 10px;cursor:pointer">Mute</button></span></div><div data-text style="min-height:3.2em"></div><a data-open hidden target="_blank" rel="noopener" style="display:block;margin-top:8px;font-size:12px;color:inherit;opacity:.85">Open in a tab for voice</a><i data-tail style="position:absolute;width:14px;height:14px;background:rgba(8,10,16,.92);border:1px solid rgba(255,255,255,.14);transform:rotate(45deg);display:none"></i>';
    const host = (root.NGGuide && NGGuide.layerHost && NGGuide.layerHost()) || document.getElementById('ngs') || document.body;
    host.appendChild(box);
    text = box.querySelector('[data-text]'); nameEl = box.querySelector('[data-name]');
    nameEl.textContent = 'NewGen guide';
    playBtn = box.querySelector('[data-play]'); muteBtn = box.querySelector('[data-mute]');
    playBtn.onclick = () => (playing ? stop() : play());
    muteBtn.onclick = () => mute(!muted);
    paintButtons();
    return box;
  }
  function paintButtons() {
    if (!box) return;
    playBtn.textContent = playing ? 'Stop' : 'Play';
    muteBtn.textContent = muted ? 'Unmute' : 'Mute';
    muteBtn.setAttribute('aria-pressed', String(muted));
  }
  // The bubble comes out of the dot and follows it: above and to the right, or flipped to fit the shell.
  let follow = 0;
  function place() {
    if (!box || box.hidden || !root.NGGuide) return;
    const p = NGGuide.dotPose(), host = NGGuide.layerHost();
    if (!p || !host || !isFinite(p.x)) return;
    const W = box.offsetWidth || 300, H = box.offsetHeight || 120, hw = host.clientWidth, hh = host.clientHeight;
    let x = p.x + 24, y = p.y - H - 18, side = 'below';
    if (x + W > hw - 8) x = p.x - W - 24;
    if (y < 8) { y = p.y + 24; side = 'above'; }
    x = Math.max(8, Math.min(x, hw - W - 8));
    y = Math.max(8, Math.min(y, hh - H - 8));
    box.style.left = x + 'px'; box.style.top = y + 'px';
    const tail = box.querySelector('[data-tail]');
    const tx = Math.max(14, Math.min(p.x - x, W - 14)) - 7;
    tail.style.display = 'block';
    tail.style.left = tx + 'px';
    tail.style.top = side === 'below' ? (H - 7) + 'px' : '-7px';
  }
  function followLoop() { place(); follow = playing ? requestAnimationFrame(followLoop) : 0; }
  function openBox(src) {
    const el = boxEl();
    if (el.hidden) { if (root.NGFerro && NGFerro.open) NGFerro.open(el, src || null); else el.hidden = false; }
    place();
    if (!follow) follow = requestAnimationFrame(followLoop);
  }
  function closeBox() {
    if (!box) return;
    if (root.NGFerro && NGFerro.close) NGFerro.close(box); else box.hidden = true;
  }
  // Types the line on. frac 0..1 is the share of the line to show. Legible at once: the first few characters always show.
  function typeTo(line, frac) {
    const n = Math.max(TYPE_FIRST, Math.min(line.length, Math.round(frac * line.length)));
    text.textContent = line.slice(0, n);
    faceOut({ mouth: mouthFor(line.charAt(n - 1)) }); // lip sync: the mouth follows the letters being spoken
  }
  // Open for vowels, half open for consonants, closed on spaces and punctuation.
  function mouthFor(ch) {
    if (!ch || /[\s.,;:!?'\u2019"\u2014\u2013()-]/.test(ch)) return 0.05;
    if (/[aeiouyAEIOUY]/.test(ch)) return 0.85;
    return 0.35;
  }

  /* ---------- voice ---------- */
  // Three voices, tried in order: Kokoro (neural), the browser's speechSynthesis, then captions.
  // Every failure keeps its reason in kokoroError: shown in the status line's tooltip and in NGTour.state().
  // The status line also offers "Open in a tab for voice" whenever the tour has to fall back to captions.
  const SILENT = 'data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAQB8AAIA+AAACABAAZGF0YQAAAAA=';
  function why() { return kokoroError ? 'neural voice: ' + kokoroError : ''; }
  function errText(e) { return (((e && e.name) || '') + (e && e.message ? (e.name ? ': ' : '') + e.message : '') || String(e)).slice(0, 160); }
  function timeoutAfter(ms, msg) { return new Promise((_, rej) => setTimeout(() => rej(new Error(msg)), ms)); }
  // Shows which voice is speaking. A silent tour is never a mystery: "Kokoro voice", "browser voice" or "captions only".
  function setVoiceStatus(t, tip) {
    const el = box && box.querySelector('[data-voice]');
    if (el) { el.textContent = t; el.title = tip || why(); }
    const a = box && box.querySelector('[data-open]');
    if (a) { a.href = openUrlOverride || (root.location && root.location.href) || '#'; a.hidden = !/^captions/.test(t); }
  }
  // One <audio> element for the neural voice. It is primed inside the Play click, so later playback is allowed.
  function audioEl() { if (!voiceEl) voiceEl = new Audio(); return voiceEl; }
  // Loads Kokoro once. Starts on the first Play; the first beat waits for it (see speak).
  function loadKokoro() {
    if (kokoroLoading) return kokoroLoading;
    kokoroLoading = (async () => {
      let stage = 'module';
      setVoiceStatus('loading neural voice…', '');
      try {
        const m = await Promise.race([import(KOKORO_URL), timeoutAfter(20000, 'module import timed out')]);
        stage = 'model';
        const opts = (device) => ({
          dtype: 'q8', device,
          progress_callback: (p) => { if (p && p.status === 'progress' && p.progress != null) setVoiceStatus('loading neural voice… ' + Math.round(p.progress) + '%', ''); },
        });
        // WebGPU where the browser has it, otherwise WASM. If WebGPU fails, WASM is tried before giving up.
        const tryLoad = async (device) => Promise.race([m.KokoroTTS.from_pretrained(KOKORO_ID, opts(device)), timeoutAfter(180000, 'model download timed out')]);
        try { kokoro = await tryLoad(root.navigator && navigator.gpu ? 'webgpu' : 'wasm'); }
        catch (e) { if (!(root.navigator && navigator.gpu)) throw e; kokoroError = 'webgpu ' + errText(e); kokoro = await tryLoad('wasm'); }
        kokoroError = '';
      } catch (e) {
        kokoro = null;
        kokoroError = stage + ' ' + errText(e);
        try { console.warn('[NGTour] neural voice unavailable: ' + kokoroError); } catch (_) { /* ignore */ }
      }
      return kokoro;
    })();
    return kokoroLoading;
  }
  // Unlocks audio and speech inside the Play click, so the browser allows them later in the tour.
  function unlockVoice() {
    try { if (root.speechSynthesis) { speechSynthesis.getVoices(); const u = new SpeechSynthesisUtterance(' '); u.volume = 0; speechSynthesis.speak(u); } } catch (e) { /* ignore */ }
    try { const AC = root.AudioContext || root.webkitAudioContext; if (AC && !root.__ngTourAC) root.__ngTourAC = new AC(); if (root.__ngTourAC && root.__ngTourAC.resume) root.__ngTourAC.resume(); } catch (e) { /* ignore */ }
    try {
      const el = audioEl();
      if (el.paused || el.ended) { el.src = SILENT; const p = el.play(); if (p && p.catch) p.catch(() => { /* ignore */ }); }
    } catch (e) { /* ignore */ }
  }
  // The voice reads the lexicon form (ng-speech.js); the screen keeps the text as written.
  const PACKS = ['crtvr'];
  const spoken = (line) => (root.NGSpeech ? NGSpeech.prepare(line, PACKS) : line);
  // 1. Kokoro: resolves true when the line has played, false if it could not play (the reason goes to kokoroError).
  function speakKokoro(line, progress) {
    return new Promise(async (resolve) => {
      let tick = 0, url = null, el = null;
      const done = (ok) => {
        clearInterval(tick);
        if (el) { el.onended = null; el.onerror = null; }
        if (url) URL.revokeObjectURL(url);
        resolve(ok);
      };
      try {
        const a = await kokoro.generate(spoken(line), { voice: VOICE });
        url = URL.createObjectURL(a.toBlob());
        el = audioEl();
        el.muted = muted;
        el.onended = () => { kokoroError = ''; done(true); };
        el.onerror = () => { kokoroError = 'playback ' + (el.error ? 'error ' + el.error.code : 'error'); done(false); };
        el.src = url;
        await el.play(); // rejects if the browser blocks playback here (sandboxed frame, no gesture)
        setVoiceStatus('Kokoro voice');
        tick = setInterval(() => progress(el.duration ? el.currentTime / el.duration : 0), 40);
      } catch (e) {
        kokoroError = 'speak ' + errText(e);
        done(false);
      }
    });
  }
  // 2. The browser's voice. If it never starts (blocked, or no voice in this frame), resolves false so captions take over.
  function speakSpeech(line, progress) {
    return new Promise((resolve) => {
      if (!root.speechSynthesis || !root.SpeechSynthesisUtterance) return resolve(false);
      let started = false, finished = false, boundary = false, tick = 0, guard = 0;
      const t0 = performance.now();
      const finish = (ok) => { if (finished) return; finished = true; clearInterval(tick); clearTimeout(guard); resolve(ok); };
      const said = spoken(line);
      const u = new SpeechSynthesisUtterance(said);
      u.volume = muted ? 0 : 1;
      u.rate = 1.02;
      u.onstart = () => { started = true; setVoiceStatus('browser voice'); };
      u.onboundary = (ev) => { boundary = true; progress(Math.min(1, ev.charIndex / said.length)); };
      u.onend = () => finish(true);
      u.onerror = () => finish(started);
      tick = setInterval(() => { if (started && !boundary) progress(Math.min(1, (performance.now() - t0) / Math.max(2000, line.length * CHAR_MS))); }, 40);
      guard = setTimeout(() => { if (!started) { try { speechSynthesis.cancel(); } catch (e) { /* ignore */ } finish(false); } }, 1200);
      try { speechSynthesis.speak(u); } catch (e) { finish(false); }
    });
  }
  // 3. Captions only: the typewriter runs on a timer, and the open-in-a-tab link appears.
  function speakCaptions(line, progress) {
    return new Promise((resolve) => {
      setVoiceStatus('captions only');
      const t0 = performance.now(), total = Math.max(2000, line.length * CHAR_MS);
      const tick = setInterval(() => { const f = (performance.now() - t0) / total; progress(Math.min(1, f)); if (f >= 1) { clearInterval(tick); resolve(); } }, 40);
    });
  }
  // The first beat waits for the neural load (it is bounded), so the voice is ready before it is needed. A failed load resolves at once.
  async function speak(line, progress) {
    if (!muted && kokoroLoading) await kokoroLoading;
    if (!muted && kokoro && await speakKokoro(line, progress)) { voice = 'kokoro'; return; }
    if (await speakSpeech(line, progress)) { voice = 'speech'; return; }
    voice = 'captions';
    return speakCaptions(line, progress);
  }

  /* ---------- faces, picked from the words ---------- */
  // First rule that matches the line wins. Presets are the 30 in ng-face.js.
  const FACE_RULES = [
    [/design study|not built|design target|TRL|not to scale|illustrative/i, 'focused', 0.7],
    [/fastest|ahead of its time|world|first/i, 'excited', 0.9],
    [/sixty years|sony|watchman|trinitron|chromatron|lineage|tube on its side/i, 'proud', 0.85],
    [/sharp|uniform|never|soft|no visible|smooth|cost/i, 'happy', 0.75],
    [/puretone|pure tone|fewest tones|recruit/i, 'thinking', 0.75],
    [/fast motion|snaps back|hz|faster|refresh/i, 'determined', 0.8],
    [/look anywhere|already there|see/i, 'joy', 0.8],
    [/triangle|primar|six|beam|gun|colou?r/i, 'curious', 0.8],
    [/gaze|eye|where you look|cone|periphery/i, 'starstruck', 0.7],
  ];
  function faceFor(line) {
    for (const [re, face, intensity] of FACE_RULES) if (re.test(line)) return { face, intensity };
    return { face: 'neutral', intensity: 0.7 };
  }
  function faceOut(o) { try { NGGuide.face(o); } catch (e) { /* ignore */ } }
  function lookAt(beat) {
    const c = NGGuide.resolveCenter(beat.target), p = NGGuide.dotPose();
    if (!c || !p) return;
    const rect = NGGuide.layerHost().getBoundingClientRect();
    faceOut({ action: 'look-at', args: { x: Math.max(-1, Math.min(1, (c[0] - p.x) / 220)), y: Math.max(-1, Math.min(1, (c[1] - p.y) / 220)) } });
  }

  /* ---------- playing ---------- */
  function program() {
    const cmds = [];
    TOUR.beats.forEach((b, i) => {
      cmds.push({ do: 'move', target: b.target, caption: b.caption, beat: i });
      if (b.mode === 'box') cmds.push({ do: 'box', target: b.target, pad: 8 });
      else if (b.mode === 'arrow') cmds.push({ do: 'arrow', to: b.target, from: { point: [root.innerWidth - 120, root.innerHeight - 160] }, bend: 0.3 });
      else cmds.push({ do: 'highlight', target: b.target, hold: 4000 });
      cmds.push({ do: 'sync', label: 'b' + i, maxMs: 30000 });
      cmds.push({ do: 'clear', what: 'all' });
    });
    cmds.push({ do: 'release' });
    return cmds;
  }

  // Speaks a beat: the face comes from the line, the guide nods as it talks, glances at the target, and reacts at the end.
  function beatSpeech(c, beat) {
    openBox(null);
    const f = faceFor(c.caption);
    faceOut({ face: f.face, intensity: f.intensity });
    faceOut({ action: 'blink' });
    lookAt(beat);
    const talk = setInterval(() => faceOut({ action: 'nod' }), 2200);
    speak(c.caption, (fr) => typeTo(c.caption, fr)).then(() => {
      clearInterval(talk);
      typeTo(c.caption, 1);
      faceOut({ mouth: null }); // hand the mouth back to the face preset
      const excited = f.face === 'excited' || f.face === 'happy' || f.face === 'proud';
      faceOut({ action: excited ? 'sparkle' : 'nod' });
      NGGuide.mark('b' + c.beat);
    });
  }

  async function play() {
    unlockVoice(); // synchronous: the press that calls play() is the gesture the browser needs
    if (!root.NGGuide) return { ok: false, errors: ['NGGuide is not attached'] };
    if (playing) return null;
    playing = true; beat = -1; paintButtons();
    boxEl();
    if (!muted && !kokoro && !kokoroLoading) loadKokoro(); // lazy: the first Play starts loading the voice
    const r = await NGGuide.run({ program: program() }, {
      onStep: (i, c) => {
        if (c.caption === undefined) return;
        beat = c.beat;
        beatSpeech(c, TOUR.beats[c.beat]);
      },
    });
    stop(true);
    return r;
  }
  function stop(quiet) {
    playing = false;
    if (voiceEl) { try { voiceEl.pause(); } catch (e) { /* ignore */ } }
    if (root.speechSynthesis) speechSynthesis.cancel();
    if (root.NGGuide) NGGuide.release('tour-stop');
    if (!quiet && box) closeBox();
    if (box) paintButtons();
    voice = null;
  }
  function mute(on) {
    muted = !!on;
    if (voiceEl) voiceEl.muted = muted;
    paintButtons();
  }

  function script() {
    return TOUR.title + '\n\n' + TOUR.beats.map((b, i) => (i + 1) + '. ' + b.caption + '  [target: "' + b.target.text + '" · ' + b.mode + ']').join('\n');
  }

  root.NGTour = {
    version: 4,
    play, stop, mute, muted: () => muted, script, unlock: unlockVoice,
    // openUrl: the page a viewer opens in a tab for the neural voice (a framed artifact cannot play it).
    config: (o) => { if (o && typeof o.openUrl === 'string') openUrlOverride = o.openUrl; },
    beats: () => TOUR.beats.slice(),
    state: () => ({ playing, beat, total: TOUR.beats.length, voice, muted, neural: !!kokoro, neuralError: kokoroError || null }),
  };
})(typeof window !== 'undefined' ? window : globalThis);
