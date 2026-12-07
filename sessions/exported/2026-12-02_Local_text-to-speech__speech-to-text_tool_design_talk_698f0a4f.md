# Local text-to-speech + speech-to-text tool: design talk

session `698f0a4f-e358-4127-bf00-2af3baf5109c` | 2026-12-02T14:35 -> 2026-12-04T16:01 (UTC) | 49 messages

### USER 2026-12-02T14:35
Background (from the session that started this one):
The user runs an algo-trading R&D project in `R:\R&D`: a Markdown knowledge base plus a Python collector in `R:\R&D\brain` that writes notes to `R:\R&D\kb`. The tool must follow the user's standing rules.

**Hard constraints**
- **Everything free and local.** No paid APIs or paid services; the user removed Apify for this reason. Do not propose cloud TTS/STT APIs, even free tiers, as the main route. Mention them only as a comparison if useful.

**Language and voice**
- The user writes in Hindi (Devanagari) with English technical terms, often by voice typing. Hindi/Hinglish quality is central.
- Reply in Hindi with English technical terms.

**Required reply format**
A project hook asks every discussion reply to end with these sections:
- Suggestions (one clear recommendation)
- My inputs
- Research / evidence (verified / memory / assumed)
- What's going wrong
- What to fix

**Repository and files**
- `R:\R&D` is a git repo with no commits. Commit nothing and switch no branch.
- Another session works in this folder too: touch only files you create for this tool.
- Never edit `.claude/settings.json`, anything in `.claude/hooks/`, or `conversation-log/`.
- Never type credentials or keys. The user creates any keys themselves.

**Downloads**
- Before downloading large models (> 1 GB) or installing system software, say the name, source and size, and ask.

Task:
The user asked for a new session to discuss **in detail** a local **text-to-speech (TTS) and speech-to-text (STT) tool**. Your job in this session is the discussion and design. Do not build anything until the user explicitly agrees to a design.

**What to do**
1. **Use cases first.** Ask the user what the tool is for, then propose sensible ones. Candidates:
   - voice typing in Hindi and English, including Hinglish code-switching;
   - dictating notes or research ideas into `R:\R&D`;
   - having reports, `kb/runs/latest.md` or a weekly digest read aloud in Hindi or English;
   - transcribing their own recordings or meetings;
   - a desktop app, CLI, or always-on hotkey.
   Ask about the interface (hotkey push-to-talk, tray app, CLI, web UI), latency expectations (live vs batch), voice cloning wishes, and where the code should live (a new folder such as `R:\R&D\tools\voice\` or a separate repo). Do not guess these.
2. **Research the current best free, local options.** Use the web and verify the details. Separate verified facts from memory.
   - **STT, especially Hindi and Hinglish:**
     - Whisper variants: faster-whisper, whisper.cpp, large-v3-turbo.
     - AI4Bharat IndicConformer / IndicWhisper.
     - NVIDIA Parakeet (v2 is English-only; v3 covers 25 European languages, check whether Hindi is included).
     - Moonshine, Vosk, sherpa-onnx.
     - Streaming / real-time options.
   - **TTS:**
     - Piper, Kokoro (check its Hindi voices), Indic Parler-TTS (AI4Bharat), F5-TTS, XTTS-v2 (note the licence), Qwen3-TTS, sherpa-onnx TTS.
     - Quality, Hindi support, CPU speed, licence (commercial vs non-commercial), voice cloning, model size.
3. **Benchmark the top 2–3 candidates per direction on this PC before recommending.** Measure real-time factor and quality on Hindi and English samples. "Best" must be measured, not assumed. Put scratch work in your scratchpad, not in the repo.
4. **Present a design with one clear recommendation.** Cover architecture, engines, interface, latency, install size and risks. Wait for the user's go-ahead before writing code.

**Facts already established (2026-12-02)**
- **STT benchmark on this PC** (5 min of an English podcast vs the publisher's transcript):
  | Engine | Speed | WER |
  |---|---|---|
  | Parakeet TDT 0.6B v2 via `onnx-asr`, int8 + Silero VAD | 16× real time | 6.8 % (after dropping "um/uh") |
  | faster-whisper `small.en`, int8 | 6.5× | 5.3 % |
  | faster-whisper `large-v3-turbo`, int8 | 4.7× | 4.8 % |
  - That was English only. **Hindi is untested.**
- **Reusable code:** `R:\R&D\brain\src\brain\asr.py` already wraps both engines (PyAV decoding to 16 kHz mono, filler removal). Read it, but do not edit the `brain/` collector unless the user asks.
- **Models already in the Hugging Face cache** (`%USERPROFILE%\.cache\huggingface\hub`):
  - Parakeet TDT v2 ONNX, Silero VAD;
  - faster-whisper `small`, `small.en` and `large-v3-turbo`;
  - `Qwen3-TTS-12Hz-0.6B-Base`, speechbrain `spkrec-ecapa-voxceleb`, Qwen3 LLMs.
  - Some of these come from the user's other projects. Check before assuming anything about them, and do not delete any.
- **PC:** Windows 11, Intel i7-14700K (20 cores), 32 GB RAM, Intel UHD 770 only (no NVIDIA GPU, so no CUDA), Python 3.11 available via `py -3.11`.

Shared notes folder for this group of sessions (outside the repo; read siblings' notes there, leave hand-over notes or large findings there instead of pasting them into messages): C:\Users\Developerpc-Rahul\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_0a824f93-c659-4316-871e-d6297d3e05a4

### CLAUDE 2026-12-02T14:50
Piper अब काम कर रहा है। Bench script में Piper को piper-tts package से चलाता हूँ, फिर बाक़ी engines।

### CLAUDE 2026-12-02T15:00
STT benchmark अभी चल रहा है (लगभग 15–20 मिनट और)। हर result आते ही मैं आगे बढ़ूँगा; पूरा होने पर TTS samples को भी STT से वापस सुनवाकर (round-trip) उनकी clarity मापूँगा, फिर design और एक साफ़ recommendation दूँगा।

### CLAUDE 2026-12-02T15:01
PostgreSQL requirement नोट कर लिया — design में `voice` schema जोड़ूँगा। Local check: PostgreSQL 18 में built-in `hindi` snowball stemmer है, `pg_trgm` उपलब्ध है, pgvector install नहीं है। STT benchmark अभी चल रहा है (Vaani multilingual model Hindi पर कमज़ोर निकला: WER 40%)।

### CLAUDE 2026-12-02T15:01
Vaani multilingual Hinglish पर भी कमज़ोर (WER 72%) — इसे बाहर कर रहा हूँ। Nemotron और Whisper के runs अभी बाक़ी हैं।

### CLAUDE 2026-12-02T15:01
Nemotron 3.5 का Hindi run शुरू हो गया है।

### CLAUDE 2026-12-02T15:02
Nemotron 3.5 Hindi: WER 11.0%, 8.5× real-time — IndicConformer (10.7%) के बराबर, पर English भी संभालता है। अब इसका Hinglish run चल रहा है।

### CLAUDE 2026-12-02T15:02
Nemotron (lang=hi) भी Hinglish में English शब्द Devanagari में लिख रहा है (strict WER 51%)। अब auto-language mode test हो रहा है — शायद वह English को Latin में रखे।

### CLAUDE 2026-12-02T15:03
Auto mode में भी वही नतीजा (WER 52%)। अब Nemotron English और फिर Whisper-turbo के runs बाक़ी हैं।

### CLAUDE 2026-12-02T15:05
Whisper-turbo के तीन runs और Parakeet English बाक़ी हैं; हर result आते ही आगे बढ़ूँगा।

### CLAUDE 2026-12-02T15:06
Whisper large-v3-turbo Hindi: WER 26.2%, सिर्फ़ 2.6× — IndicConformer/Nemotron (~11%) से काफ़ी पीछे। अब इसका Hinglish run चल रहा है।

### CLAUDE 2026-12-02T15:06
Whisper Hinglish run चल रहा है; उसके बाद Whisper English और Parakeet English बाक़ी हैं।

### CLAUDE 2026-12-02T15:09
Whisper Hinglish: WER 55%, 1.4× — यह भी English को Devanagari में लिखता है और धीमा है। English runs बाक़ी हैं; उसके बाद Whisper का "mixed-script prompt" trick test करूँगा।

### CLAUDE 2026-12-02T15:09
Whisper English run चल रहा है।

### CLAUDE 2026-12-02T15:11
Whisper-turbo English: WER 4.2% (सबसे अच्छा English), 2.4×। अब आख़िरी run — Parakeet English।

### CLAUDE 2026-12-02T15:11
Parakeet English run चल रहा है — यह आख़िरी है।

### CLAUDE 2026-12-02T15:20
# Local Voice Tool: research, benchmarks और design

कुछ build नहीं किया है। मैंने options research किए, इस PC पर उन्हें measure किया और नीचे design दिया है। पूरे नतीजे shared notes की `voice-tool-benchmarks-2026-12-02.md` में हैं। **Brain collector के लिए भी एक बात ज़रूरी है:** Windows background Python process को लगभग 3× धीमा कर देता है (EcoQoS throttling)। Throttling हटाने पर Parakeet 34.8× चला, जबकि पहले 16× मापा गया था।

## आपकी ज़रूरतें (आपके जवाब)
- **चारों use:** हर app में voice typing, R&D notes dictate करना, reports पढ़कर सुनाना, recordings transcribe करना।
- **Interface:** tray + hotkey, CLI और web UI, तीनों।
- **Priority:** speed से ज़्यादा accuracy।
- **TTS:** अभी एक अच्छी ready Hindi voice; अपनी आवाज़ (cloning) बाद में।
- **Storage:** STT/TTS का हर input और output PostgreSQL में (brain session से आई requirement)।

## Benchmark: इस PC पर measured
**STT** (CPU, int8)। Test data: 40 Hindi clips (FLEURS), 40 Hinglish clips (MUCS; इनमें Hindi Devanagari में और English Latin में लिखी है) और 20 English clips।

| Engine | Hindi WER | Hinglish में English शब्द Latin में | English WER | Speed |
|---|---|---|---|---|
| **Nemotron 3.5 streaming** (475 MB, Hindi+English) | 11.0% | 0% | 8.6% | 8.5× |
| IndicConformer-hi (138 MB, सिर्फ़ Hindi) | **10.7%** | 0% | — | **22×** |
| Whisper large-v3-turbo | 26.2% | 26% | **4.2%** | 1.4–2.6× |
| Whisper turbo + mixed-script prompt | — | **62%** | — | 1.2× |
| Parakeet v2 (सिर्फ़ English) | — | — | **4.2%** | **34.8×** |

- **मुख्य बात:** सभी Hindi models English शब्द सही *सुनते* हैं, पर उन्हें Devanagari में *लिखते* हैं ("डॉक्यूमेंट", "फॉर्मेटिंग")।
- English शब्दों को glossary से अपने-आप Latin में बदलने का तरीका मैंने test करके **rejected** किया। इससे pure Hindi के 2–6% शब्द ग़लत बदल गए (प्रस्तुति→appreciate, करता→chart)।
- सुरक्षित तरीका सिर्फ़ **exact-spelling replacement list** है (बैकटेस्ट→backtest), जिसे आप समय के साथ बढ़ाते जाएँ।

**TTS:** हर engine ने वही text पढ़ा। Clarity मापने के लिए हर audio को STT से वापस लिखवाया; error जितना कम, उतना साफ़।

| Engine | Speed | Hindi | Hinglish | English | Size / licence |
|---|---|---|---|---|---|
| **Supertonic 3** (10 voices) | 8× | **0.0** | **20.9** | **4.8** | 139 MB, no torch; weights OpenRAIL-M |
| Kokoro-82M | 6–7× | 1.5–3.0 | 33.0 | **4.8** | 92 MB; Hinglish में English शब्दों के आसपास "इन…ही" जोड़ देता है |
| Indus Pocket TTS | 6.6× | 9.0 | 39.6 | 10.7 | 438 MB + torch; कुछ शब्द slur करता है |
| Piper Hindi | 55–60× | 0–3 | 34–36 | 17.9 | English ख़राब पढ़ता है; voice-data का licence NC या अस्पष्ट |

- Qwen3-TTS में Hindi नहीं है (verified), इसलिए cache में पड़ा model यहाँ काम का नहीं।
- **Samples का page भेज दिया है।** आवाज़ की naturalness कान से ही तय होगी, उसे सुनकर बताइए।

## Recommended design
```
voice-service (एक background process, 127.0.0.1, EcoQoS opt-out, models RAM में)
 ├─ STT: Nemotron 3.5 (Hindi/Hinglish/English, auto language)
 │        + Parakeet v2 (लंबी English files) + replacement list
 │        [optional "mixed-script" mode: Whisper + prompt, धीमा]
 ├─ TTS: Supertonic 3 (Hindi + English) + number normaliser (1.8 → "एक दशमलव आठ")
 │        + Markdown → speech (links, tables साफ़)
 ├─ Storage: PostgreSQL schema voice + audio files on R:
 │        + DB बंद हो तो JSONL spool, बाद में replay
 └─ Clients:
     • Tray: F9 दबाकर रखो = cursor पर type; F10 = note में save;
             F11 = selected text पढ़ो; Esc = रोको
     • CLI: voice transcribe a.mp3 | voice speak kb/runs/latest.md | voice search "backtest"
     • Web UI (localhost): record, upload, speak, history/search
```
- **Latency:**
  - 10 sec बोलने पर key छोड़ने के ~1.2 sec बाद text आएगा (Nemotron)।
  - Whisper वाले mode में ~8 sec लगेंगे।
  - TTS sentence-by-sentence चलेगा, इसलिए आवाज़ ~0.5 sec में शुरू हो जाएगी।
- **Install:**
  - लगभग 1 GB नए models; Parakeet और Whisper पहले से cache में हैं।
  - PyTorch नहीं चाहिए; सब ONNX पर चलेगा।
  - C: पर सिर्फ़ ~17 GB जगह बची है, इसलिए models और audio R: पर रखूँगा।
- **PostgreSQL (`voice` schema), brain जैसा shape:**
  - `voice.audio`: path, sha256, duration, format, origin (mic, file या tts)
  - `voice.transcripts`: text, segments jsonb, engine/model, language, audio_s, proc_s, rtf, mode, target, created_at, और tsvector GIN index
  - `voice.speech`: input text, source, voice, output audio, timings
- **Phases:**
  1. Service + CLI + push-to-talk tray + DB
  2. Read-aloud hotkey + web UI
  3. Voice cloning, उसका अलग benchmark करके। Candidates: IndicF5 (MIT), pocket-tts-hindi (CC-BY), Chatterbox Hindi (MIT, watermark)। XTTS-v2 नहीं लूँगा, उसका licence non-commercial है।

**Approve करने का मतलब यह होगा** कि code `R:\R&D\tools\voice\` में बनेगा (अपना pyproject और venv, brain को नहीं छूएगा) और audio `R:\R&D\voice-data\` में जाएगा (git-ignored)। कोई और जगह चाहिए तो बता दीजिए।

---

**Suggestions:** Approve करने से पहले अपनी आवाज़ में 13 वाक्य record कीजिए (~3 मिनट; recorder तैयार है)। Hinglish में default engine Nemotron रहे या Whisper-prompt mode, यह आपके mic और accent पर ही सही तय होगा। मेरी recommendation फिर भी **Nemotron 3.5 + Supertonic 3** है।

**My inputs:**
- Claude को भेजे गए text में "बैकटेस्ट" और "backtest" दोनों बराबर काम करते हैं। Script की दिक्कत notes पढ़ने और search में ही आती है, और वहाँ replacement list काफ़ी है।
- "हर app में typing" के साथ "सब कुछ DB में save" का मतलब है कि private बातें भी log होंगी। इसके लिए tray में एक "private mode" toggle देना ठीक रहेगा।
- English report को Hindi में सुनाने के लिए पहले translation चाहिए, और TTS translate नहीं करता। Hindi digest Thursday के Claude research run से बनवाना बेहतर है, local छोटे LLM की quality कमज़ोर है।

**Research / evidence:**
- **Verified (इस PC पर चलाकर):** ऊपर की दोनों tables, EcoQoS throttling, PostgreSQL 18 में `hindi` stemmer और `pg_trgm` का होना, और pgvector का न होना।
- **Verified (web, primary sources):** Parakeet v3 में Hindi नहीं है, Qwen3-TTS में Hindi नहीं है, और Supertonic/Indus model cards।
- **Assumed:**
  - FLEURS (पढ़ी हुई speech) और MUCS (tutorials) आपकी रोज़ की बोली नहीं हैं।
  - Nemotron licence (OpenMDW) के text की पूरी जाँच नहीं की।
  - PostgreSQL का parser Devanagari शब्दों को matra पर तोड़ सकता है; यह DB access मिलने पर test करना है।

**What's going wrong:**
- पहले का "Parakeet 16×" शायद throttled measurement था, इसलिए scheduled collector run भी धीमा चल रहा हो सकता है।
- Supertonic का upstream repo Sep 2026 में archive हो गया है, यानी आगे कोई update नहीं आएगा। Model files stable हैं और Kokoro fallback है।
- PostgreSQL अभी सभी network interfaces पर listen कर रहा है, जबकि इसमें आपकी voice notes जाएँगी।
- Admin (elevated) windows में यह tool type नहीं कर पाएगा। यह Windows की पाबंदी (UIPI) है।

**What to fix:**
1. सबसे ज़रूरी: PostgreSQL में `listen_addresses = 'localhost'` कर दीजिए।
2. Brain collector में EcoQoS opt-out जोड़ना चाहिए (ctypes की ~10 lines)। यह brain session का काम है, मैंने इसे notes में लिख दिया है।
3. Approve करने से पहले samples सुनकर voice चुनिए और 13 वाक्य record कीजिए।

### CLAUDE 2026-12-02T15:21
Tech-radar session ने मेरे STT benchmark का तरीक़ा पूछा था, ताकि वह सब दोबारा न चलाना पड़े। मैंने इसका पूरा ब्योरा shared notes में `voice-tool-bench.md` में लिख दिया और उस session को छोटा जवाब भेज दिया। उसमें ये बातें हैं: files कहाँ हैं, test data कहाँ से है और उसका licence क्या है, कौन-सा model किस runtime पर चला, और scoring कैसे हुई। साथ में यह भी लिखा कि shared harness पर मैं राज़ी हूँ, बशर्ते Windows की EcoQoS throttling बंद करके चलाया जाए, वरना speed ~3× ग़लत आती है। Shared harness बने या नहीं, यह फ़ैसला आपका है। मैंने `brain/` को नहीं छुआ।

**Correction:** पिछले जवाब में मैंने Hinglish के लिए "40 clips" लिखा था। अब देखा कि ये सारे clips **एक ही recording** से हैं: एक speaker, एक LibreOffice tutorial। इसलिए Hinglish वाला नतीजा कमज़ोर सबूत है। Hindi (FLEURS, कई speakers) और English के नतीजे ठीक हैं।

---

**Suggestions:** Engine चुनने से पहले अपनी आवाज़ में 13 वाक्य record कर लीजिए (~3 मिनट)। Hinglish पर इससे बेहतर सबूत अभी हमारे पास नहीं है।

**My inputs:** इस correction के बाद Hinglish में Nemotron और Whisper-prompt की तुलना ज़्यादातर अंदाज़ा है। Hindi और English की तुलना measured है।

**Research / evidence:** मैंने चार बातें खुद check कीं:
- MUCS के सभी 40 clips के file names में एक ही recording ID (`103085_w5Jyq3XMbb3WwiKQ`) है।
- FLEURS का licence CC-BY-4.0 है (HF card)।
- `ujs/hinglish` के HF card पर कोई licence नहीं लिखा।
- Nemotron का 0.6B streaming model ही test हुआ, 30B Transcribe नहीं।

**What's going wrong:** Hinglish test में एक ही speaker था, इसलिए उसके नतीजे बाक़ी सब पर लागू नहीं माने जा सकते।

**What to fix:**
1. आपकी अपनी recording (13 वाक्य)।
2. अगर shared harness बने, तो Hinglish clips कई recordings से लिए जाएँ।

### CLAUDE 2026-12-02T15:29
The benchmark is finished, so the progress monitor expiring changes nothing. The design is still waiting for your go-ahead or for your own voice test.

### CLAUDE 2026-12-02T15:35
दूसरा monitor भी expire हो गया; यह सिर्फ़ एक automatic notice है, इसके लिए कुछ करना नहीं है। सारे runs पहले ही पूरे हो चुके हैं। Design अब भी आपकी मंज़ूरी या आपके voice test का इंतज़ार कर रहा है।

### USER 2026-12-03T03:11
पहले voice test

### CLAUDE 2026-12-03T03:11
Scratch tools और models सब मौजूद हैं, mic EPOS headset है। अब Terminal panel में recorder खोल रहा हूँ।

### CLAUDE 2026-12-03T03:12
Now the per-sentence report script: it will show your own sentences with every engine's output side by side.

### CLAUDE 2026-12-03T03:12
Recorder [voice test recorder](#terminal/c1) tab में आपका इंतज़ार कर रहा है। Terminal panel खोलकर उस tab में:

1. **Enter** दबाइए और screen पर दिखा वाक्य बोलिए, वैसे ही जैसे आप सामान्य रूप से dictate करते हैं।
2. वाक्य पूरा होते ही फिर **Enter** दबाइए।
3. कुल 13 वाक्य हैं: 4 Hindi, 6 Hinglish और 3 English। ग़लती हो जाए तो `r` दबाकर पिछला वाक्य दोबारा record कर सकते हैं, और कोई वाक्य छोड़ना हो तो `s`।

Recordings सिर्फ़ इस PC के scratch folder में save होंगी, कहीं upload नहीं होंगी। Recording पूरी होते ही मैं अपने-आप पाँच engines चलाऊँगा: Nemotron (hi और auto), IndicConformer, Whisper (बिना prompt और prompt के साथ) और Parakeet। फिर हर वाक्य पर हर engine का output आपको दिखाऊँगा। Whisper वाले prompt में आपके test वाक्यों का कोई English शब्द नहीं है, ताकि नतीजा निष्पक्ष रहे।

### USER 2026-12-03T04:21
CMD में कुछ अच्छे से दिख नहीं रहा है, तो मैं कुछ पढ़ नहीं पाया हूँ। मैंने तुम्हें स्क्रीनशॉट भी भेजा, वो स्क्रीनशॉट भी चेक कर लो और सारी चीज़ें पहले करेक्ट कर लो, उसके बाद मैं रीड करता हूँ।

### USER 2026-12-03T04:08
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
1. Primary Request and Intent:
   - This is a side session started by the parent session `local_0a824f93-c659-4316-871e-d6297d3e05a4` ("Trading brain: build data collector"). The task is to **discuss and design in detail** a local **text-to-speech (TTS) and speech-to-text (STT) tool** for the user's algo-trading R&D project at `R:\R&D`. **Do not build anything until the user explicitly agrees to a design.**
   - Steps given:
     1. Use cases first: ask the user, never guess. This covered interface, latency, voice cloning and code location.
     2. Research the best free, local options with the web, separating verified facts from memory.
     3. Benchmark the top 2–3 candidates per direction on this PC (RTF and quality on Hindi and English), with scratch work in the scratchpad.
     4. Present a design with one clear recommendation: architecture, engines, interface, latency, install size, risks. Wait for go-ahead.
   - Constraints from the task (preserve verbatim):
     - "**Everything free and local.** No paid APIs or paid services; the user removed Apify for this reason. Do not propose cloud TTS/STT APIs, even free tiers, as the main route. Mention them only as a comparison if useful."
     - "`R:\R&D` is a git repo with no commits. Commit nothing and switch no branch."
     - "Another session works in this folder too: touch only files you create for this tool."
     - "Never edit `.claude/settings.json`, anything in `.claude/hooks/`, or `conversation-log/`."
     - "Never type credentials or keys. The user creates any keys themselves."
     - "Before downloading large models (> 1 GB) or installing system software, say the name, source and size, and ask."
     - "Put scratch work in your scratchpad, not in the repo."
     - `brain/src/brain/asr.py`: "Read it, but do not edit the `brain/` collector unless the user asks."
     - HF cache models: "Some of these come from the user's other projects. Check before assuming anything about them, and do not delete any."
   - Language and format: reply in Hindi (Devanagari) with English technical terms. The project hook requires each discussion reply to end with **Suggestions** (one clear recommendation), **My inputs**, **Research / evidence** (verified / memory / assumed), **What's going wrong**, **What to fix**. Every turn with tool use ends with `mcp__ccd_turn__wrap_up` before the closing message.
   - The user's answers:
     - Use cases: all four (voice typing in any app, dictating R&D notes, reading reports aloud, transcribing recordings).
     - Interface: "above all needed" (tray + global hotkey, CLI and local web UI).
     - Latency: "Speed matter नहीं करती", so accuracy comes before speed.
     - TTS: "right now कोई अच्छी ready Hindi voice", with cloning of their own voice noted as a future feature.
     - Own-voice recording: first "बाद में", now "पहले voice test".
   - Added requirement (relayed by the parent session from the user): "jitni bhi collect ho raha hai aur output mil raha hai wo sari chise postgreSQL me store honi chahiye."
     - PostgreSQL 18: Windows service `postgresql-x64-18`, port 5432, currently listening on all interfaces. Role `brain`, database `trading_brain`, `DATABASE_URL=postgresql://[REDACTED-url-password]@localhost:5432/trading_brain` in `.env`.
     - **"Never type or ask for the password."**
     - Use schema `voice`. Transcripts shape: full text, segments jsonb `[{start,end,speaker,text}]`, engine/model, audio duration, processing seconds, RTF, language, created_at.
     - "Audio: keep audio files on disk. Put only path, sha256, duration and format in the DB, not bytea." Add tsvector + GIN for search.

2. Key Technical Concepts:
   - Windows 11, i7-14700K (8 P-cores, 12 E-cores), 32 GB RAM, no NVIDIA GPU. Python 3.11 via uv venvs. **C: drive about 17–19 GB free (97 % used); R: has 185 GB free.**
   - **Windows EcoQoS power throttling** slows background Python processes about 3× after the first call. Fix: `SetProcessInformation(ProcessPowerThrottling=4, {Version=1, ControlMask=EXECUTION_SPEED 0x1, StateMask=0})`. Pinning to P-cores alone did not fix it.
   - **STT engines:**
     - Nemotron-3.5-ASR-streaming 0.6B (sherpa-onnx `OnlineRecognizer.from_transducer`, `stream.set_option("language","hi"|"en"|"auto")`).
     - IndicConformer-hi ONNX via onnx-asr.
     - faster-whisper large-v3-turbo int8, with an `initial_prompt` mixed-script trick.
     - Parakeet TDT v2 via onnx-asr.
     - Vaani FastConformer multi ONNX (rejected).
   - **TTS engines:**
     - Supertonic 3 via sherpa-onnx (`OfflineTtsSupertonicModelConfig`, `gen_config.extra["lang"]`).
     - Kokoro-82M via kokoro-onnx (espeakng-loader).
     - Indus Pocket TTS (pocket-tts@0c2db3b, torch CPU).
     - Piper hi_IN via the `piper-tts` package (`PiperVoice`); the sherpa-onnx 2.0.3 Piper frontend failed.
   - **Metrics:**
     - WER/CER after a custom `norm()`.
     - **phCER**: script-agnostic consonant-skeleton CER (डॉक्यूमेंट = document = `dkmnt`).
     - **enLat%**: share of English words kept in Latin script.
     - TTS quality: intelligibility by STT round trip.
   - All Hindi models write English words in Devanagari. Glossary back-transliteration by skeleton matching was rejected for false positives. Only an exact-spelling replacement list is safe.
   - Test data via the HF datasets-server rows API (no login): FLEURS hi_in/en_us validation (CC-BY-4.0) and `ujs/hinglish` (MUCS-2021). **All 40 Hinglish clips come from one recording, i.e. one speaker and one topic.**
   - PostgreSQL 18 at `F:\Program Files\PostgreSQL\18`: a `hindi` snowball stemmer and `pg_trgm` are present; pgvector is not installed.

3. Files and Code Sections:
   - Scratchpad: `C:\Users\Developerpc-Rahul\AppData\Local\Temp\claude\0ae2b9b1e53cc7f6\698f0a4f-e358-4127-bf00-2af3baf5109c\scratchpad\` (short form `C:\Users\DEVELO~1\...`). Venvs are `bench/` (STT, plus wordfreq and sounddevice) and `tts/` (torch 2.15 CPU, pocket-tts, kokoro-onnx, sherpa-onnx, piper-tts).
   - **Models in `models/`:**
     - `sherpa-onnx-nemotron-3.5-asr-streaming-0.6b-560ms-int8-2026-06-11` (encoder 658 MB)
     - `sherpa-onnx-supertonic-3-tts-int8-2026-05-11`
     - `vits-piper-hi_IN-rohan-medium`
     - `vits-piper-hi_IN-priyamvada-medium`
     - `indus-pocket-tts`
     - `kokoro` (int8 and fp32 onnx, voices-v1.0.bin)
     - IndicConformer and Vaani are in the scratch HF cache `hf/`.
   - **Data in `data/{fleurs_hi,fleurs_en,mucs_hinglish}/`** with `manifest.jsonl`. Results files: `stt_results.jsonl`, `stt_prompt.jsonl`, `tts_final/results.jsonl` with wavs, `tts_rt.jsonl`.
   - **`perf_fix.py`** (imported by both bench scripts; env `PERF_NOTHROTTLE=1`, `PERF_PCORES=1`):
     ```python
     class _PPTS(ctypes.Structure):
         _fields_ = [("Version", wintypes.ULONG), ("ControlMask", wintypes.ULONG), ("StateMask", wintypes.ULONG)]
     def apply():
         k32 = ctypes.WinDLL("kernel32", use_last_error=True)
         k32.GetCurrentProcess.restype = wintypes.HANDLE
         k32.SetProcessInformation.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
         k32.SetProcessAffinityMask.argtypes = [wintypes.HANDLE, ctypes.c_size_t]
         h = k32.GetCurrentProcess()
         if os.environ.get("PERF_NOTHROTTLE") == "1":
             s = _PPTS(1, 0x1, 0x0)
             ok = k32.SetProcessInformation(h, 4, ctypes.byref(s), ctypes.sizeof(s))
         if os.environ.get("PERF_PCORES") == "1":
             ok = k32.SetProcessAffinityMask(h, ctypes.c_size_t(0xFFFF))
     apply()
     ```
   - **`bench_stt.py`** (current). Usage: `bench_stt.py <manifest> <engine fw|onnxasr|hf|nemotron> <model> [--lang] [--limit] [--threads 8] [--out] [--tag]`.
     - Decoding: PyAV to 16 kHz mono float32.
     - `norm()`: NFC, lowercase, drop ZWJ/ZWNJ, strip nukta U+093C, U+0901→U+0902, strip punctuation (incl. ।॥), collapse whitespace.
     - fw: `transcribe(wave, language=self.lang, beam_size=5, vad_filter=False, condition_on_previous_text=False, initial_prompt=os.environ.get("FW_PROMPT") or None)`.
     - onnxasr: `onnx_asr.load_model(model, quantization="int8" if "int8" not in model else None)`.
     - nemotron:
       ```python
       s = self.m.create_stream()
       if self.lang: s.set_option("language", self.lang)
       s.accept_waveform(SR, wave)
       s.accept_waveform(SR, np.zeros(int(1.5 * SR), dtype=np.float32))
       s.input_finished()
       while self.m.is_ready(s): self.m.decode_stream(s)
       return self.m.get_result(s)
       ```
     - 1 s warm-up. The summary holds speed_x = audio_s/proc_s, wer, cer, load_s and tag (added this session). Each run appends `{"summary","rows"}` (rows carry hyp, proc_s, audio_s) to `--out`.
   - **`analyze_stt.py`**: `skeleton()` maps Devanagari consonants to Latin (`zip("कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसह","kkggncccjnttddnttddnpfbbmyrlvsssh")`, plus nukta letters and anusvara→n). It applies digraph rules (ph→f, sh→s, …, c before e/i/y → s, otherwise k), drops `[aeiouyh]` and collapses repeats. Prints WER, CER, phCER and, for Hinglish, enLat%.
   - **`restore_english.py`**: the rejected glossary experiment (wordfreq top 20k + kb terms, skeleton match).
   - **`bench_tts.py`**: engines indus / kokoro / supertonic / piper-*. Three texts: hi (रणनीतियाँ…), mx (Hinglish with "Sharpe ratio 1.8", "12%"), en. `OUT = HERE / os.environ.get("TTS_OUT","tts_out")`, `HERE = Path(__file__).resolve().parent`. Piper now runs via `PiperVoice.load(onnx, config_path=onnx+".json")` and `synthesize()` chunks with `.audio_float_array`.
   - **`make_listen_page.py`**: builds an HTML page with base64 MP3 audio (ffmpeg) and notes from `tts_notes.json`.
   - **`fetch_testsets.py`**: rows API fetcher; run with `python -I`.
   - **`record_my_voice.py`**: Enter starts and stops a sentence; `s` skip, `r` redo, `q` quit. Saves 16 kHz WAVs to `myvoice/` plus `manifest.jsonl`. The 13 sentences:
     - hi1 "आज बाज़ार में काफ़ी उतार-चढ़ाव रहा, लेकिन शाम तक सब शांत हो गया।"
     - hi2 "हमें हर हफ़्ते नई रणनीतियों की सूची बनानी चाहिए और उनका परीक्षण करना चाहिए।"
     - hi3 "जोखिम कम रखने के लिए हर सौदे में पूँजी का बहुत छोटा हिस्सा लगाएँगे।"
     - hi4 "पिछले साल के आँकड़े देखकर लगता है कि यह तरीका लंबे समय तक नहीं चलेगा।"
     - mx1 "कल रात वाला backtest दोबारा run करो और Sharpe ratio check करो।"
     - mx2 "इस strategy का maximum drawdown बहुत ज़्यादा है, position size आधा कर दो।"
     - mx3 "Podcast के transcript से जो ideas मिले हैं उन्हें knowledge base में डाल दो।"
     - mx4 "Moving average crossover पर slippage और brokerage जोड़कर फिर से test करना है।"
     - mx5 "मुझे लगता है options data में कुछ missing values हैं, पहले उन्हें clean करो।"
     - mx6 "Weekly report Hindi में पढ़कर सुनाओ और important points अलग से note कर लो।"
     - en1 "Run the momentum strategy on bank nifty futures with a short lookback window."
     - en2 "The walk forward test shows the edge disappears after transaction costs."
     - en3 "Please summarise this week's research notes and list the top three ideas."
   - **`run_myvoice.sh`** (new, not yet run):
     ```bash
     SP=".../scratchpad"; cd "$SP"; export PERF_NOTHROTTLE=1 PYTHONIOENCODING=utf-8
     PY=bench/Scripts/python.exe; NEM="$SP/models/sherpa-onnx-nemotron-3.5-asr-streaming-0.6b-560ms-int8-2026-06-11"
     M=myvoice/manifest.jsonl; OUT=myvoice_results.jsonl
     # style-only prompt: shares no English term with the 13 test sentences (no leakage)
     PROMPT="मेरे portfolio का volatility target बदलना है, और entry signal के लिए RSI indicator देखो।"
     run() { echo ">>> $*"; $PY bench_stt.py "$@" --threads 8 --out $OUT 2>&1 | grep -E '^\{|Error|error' | cut -c1-220; }
     run $M nemotron "$NEM" --lang hi
     run $M nemotron "$NEM" --lang auto
     HF_HUB_CACHE="$SP/hf" run $M onnxasr OpenVoiceOS/ai4bharat-indicconformer-hi-onnx
     run $M fw large-v3-turbo --lang hi
     FW_PROMPT="$PROMPT" run $M fw large-v3-turbo --lang hi --tag prompt
     run $M onnxasr nemo-parakeet-tdt-0.6b-v2
     echo DONE
     ```
   - **`report_myvoice.py`** (new, syntax-checked): reads `myvoice_results.jsonl` and labels each run (Nemotron 3.5 (lang), IndicConformer-hi, Whisper turbo [+ prompt], Parakeet v2 (en)). It builds a Markdown table per engine (speed; Hindi WER/phCER; Hinglish WER/phCER/enLat; English WER/phCER) and a per-sentence listing of every engine's hypothesis. Optional argv[1] writes the output to a file.
   - **Shared notes folder** `C:\Users\Developerpc-Rahul\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_0a824f93-c659-4316-871e-d6297d3e05a4\`:
     - `voice-tts-samples.html` (listening page, 2.96 MB, sent to the user)
     - `voice-tool-benchmarks-2026-12-02.md` (results plus the EcoQoS finding for brain)
     - `voice-tool-bench.md` (method details for the tech-radar session)
   - **Memory:** `C:\Users\Developerpc-Rahul\.claude\projects\R--R-D\memory\voice-tool-design.md`, plus a pointer line added to `MEMORY.md`.
   - **Read only:** `R:\R&D\brain\src\brain\asr.py` (LocalAsr wrapper: PyAV decode, parakeet/whisper, drop_fillers), `brain/pyproject.toml`, `kb/runs/latest.md`, README.md, and the handover note in sibling notes `local_7cb9dea8…/brain-collector-handover.md`.

4. Errors and fixes:
   - **Piper via sherpa-onnx 2.0.3:** "phoneme_codepoints is empty, no lexicon, and no frontend available", leading to sr=0 and a ZeroDivisionError. Fixed by switching to the `piper-tts` 1.8.0 package (`PiperVoice`).
   - **Inconsistent TTS speed** (first call 8×, later calls about 2.8×): Windows EcoQoS throttling. Fixed with `perf_fix.py` and `PERF_NOTHROTTLE=1`.
   - **perf_fix error 6 (invalid handle):** ctypes truncated the pseudo-handle. Fixed by setting `restype=wintypes.HANDLE` and `argtypes`.
   - **`rm -f tts_out/*` blocked by a safety check:** not retried. Used a new output folder via `TTS_OUT=tts_final` instead.
   - **hiWER metric was flawed** (identical values across models): replaced with the phCER skeleton metric. फ was wrongly mapped to p; fixed to f.
   - **Whisper prompt for the own-voice test:** it originally reused mx1/mx2 (leakage). Changed to a non-overlapping prompt.
   - **Hinglish test set:** discovered that all 40 clips come from one recording. The claim was corrected to the user and noted for the tech-radar session.

5. Problem Solving:
   - **Measured STT (EcoQoS off, int8, 8 threads):**

     | Engine | Hindi | Hinglish | English | Speed |
     |---|---|---|---|---|
     | IndicConformer-hi | WER 10.74 / CER 4.28 / phCER 4.1 | WER 54.69, phCER 27.8, enLat 0 | — | 22.8× |
     | Nemotron hi | WER 11.04 / CER 5.13 | WER 51.33, phCER 24.2, enLat 0 (auto: 51.86 / 25.4 / 0.8) | WER 8.64 | about 8.5× |
     | Whisper turbo | WER 26.2 / CER 9.33 | WER 55.4, enLat 25.8 | WER 4.19 | 2.6× hi, 1.37× Hinglish, 2.41× en |
     | Whisper + prompt | — | WER 51.33, phCER 27.0, **enLat 62.1** | — | 1.17× |
     | Parakeet v2 | — | — | WER 4.19 | 34.76× (the earlier 16× was probably throttled) |
     | Vaani | 39.66 | 72.39 | 18.06 | rejected |

   - **Measured TTS** (speed; round-trip phCER hi / mx / en):

     | Engine | Speed | Hindi | Hinglish | English |
     |---|---|---|---|---|
     | Supertonic 3 | 8× | 0.0 | 20.9 | 4.8 |
     | Kokoro | 6–7× | 1.5–3.0 | 33 ("इन…ही" artifacts) | 4.8 |
     | Indus | 6.6× | 9.0 | 39.6 | 10.7 |
     | Piper | 55–60× | 0–3 | 34–36 | 17.9 |

     Qwen3-TTS has no Hindi.
   - **Design presented, awaiting approval:**
     - One background voice-service on 127.0.0.1 with EcoQoS opt-out.
     - STT: Nemotron 3.5 (auto) as default, Parakeet v2 for English files, an exact replacement list, and an optional Whisper+prompt mixed-script mode.
     - TTS: Supertonic 3, plus a number normaliser (reuse Indus's MIT hi-IN normaliser) and Markdown→speech.
     - Storage: PostgreSQL schema `voice` (`voice.audio`, `voice.transcripts` with generated tsvector 'simple' + GIN, `voice.speech`), audio on R:, and a JSONL spool if the DB is down.
     - Clients:
       - Tray: F9 hold types via clipboard paste, F10 saves a note, F11 reads the selection, Esc stops.
       - CLI: `voice transcribe` / `speak` / `search`.
       - Web UI.
     - Phases: 1 (service, CLI, tray, DB), 2 (read-aloud, web UI), 3 (cloning; candidates IndicF5, pocket-tts-hindi, Chatterbox; not XTTS-v2, which is non-commercial).
     - Proposed locations: `R:\R&D\tools\voice\` and `R:\R&D\voice-data\` (git-ignored), pending the user's confirmation.
     - Risks: Supertonic repo archived; Nemotron licence (OpenMDW) not fully verified; PG listening on all interfaces; UIPI blocks typing into admin windows; privacy (suggest a private-mode toggle); PG parser behaviour on Devanagari untested; test-data bias.

6. All user messages:
   - Initial task message (from the parent session, with the background and constraints listed in section 1).
   - AskUserQuestion answers:
     - Use cases: "Voice typing (हर app में), R&D notes dictate करना, Reports पढ़कर सुनाना (TTS), Recordings transcribe करना".
     - Interface: "above all needed".
     - Latency: "Speed matter नहीं करती".
     - TTS voice: "right now कोई अच्छी ready Hindi voice / Model की अपनी natural Hindi/English voice काफ़ी है। हल्का और तेज़ (CPU पर)। but note for feature to मेरी अपनी आवाज़ (clone) …".
   - AskUserQuestion answer on recording own voice: "बाद में".
   - "पहले voice test" (the user's choice on the approval question; the most recent user message).
   - Cross-session messages from the parent session (PostgreSQL requirement) and from the tech-radar session `local_951a2272-ddc4-4dab-b1d6-cbbc15eede5d` (benchmark details). These are not user-typed; both were handled.

7. Pending Tasks:
   - Wait for the user to finish recording 13 sentences in terminal tab `c1`. Background task `bn9y8nu0y` waits for `myvoice/manifest.jsonl` and notifies on completion.
   - Then run `run_myvoice.sh` (sequential, in the background), then `report_myvoice.py` (write the report to the shared notes folder, e.g. `voice-myvoice-test.md`, and show it to the user).
   - Update the STT default recommendation (Nemotron vs IndicConformer vs Whisper+prompt) based on the user's own voice. Then ask again for design approval and confirmation of code and audio locations (recommended `R:\R&D\tools\voice\` and `R:\R&D\voice-data\`).
   - The user has not yet said which TTS voice they prefer from the listening page.
   - Do not build anything until the user explicitly approves.
   - Plan list (update_plan), 4 steps:
     1. Check scratchpad tools still exist (done).
     2. Open recorder for user's 13 sentences (in progress).
     3. Run STT engines on user's recordings.
     4. Compare results and update recommendation.

8. Current Work:
   After the user chose "पहले voice test", I:
   - verified that the scratchpad, models and mic (EPOS PC 8 USB) are intact;
   - launched the recorder in a Terminal panel tab (tab_id `c1`, title "voice test recorder", cwd `R:\R&D`) with the command `& '...\scratchpad\bench\Scripts\python.exe' '...\scratchpad\record_my_voice.py'` (it is showing sentence 1/13);
   - started background task `bn9y8nu0y`: `until [ -f ".../scratchpad/myvoice/manifest.jsonl" ]; do sleep 2; done; echo "recording finished"`;
   - wrote `run_myvoice.sh` (non-leaking style prompt) and `report_myvoice.py`, added `--tag` to `bench_stt.py`, and syntax-checked all three;
   - told the user in Hindi how to record (Enter to start and stop, `r` redo, `s` skip; private, stays on the PC) and that five engines will then run, with per-sentence output shown.

9. Optional Next Step:
   When task `bn9y8nu0y` reports "recording finished":
   - Run `bash ".../scratchpad/run_myvoice.sh"` in the background (sequential, EcoQoS off).
   - Then run `bench/Scripts/python.exe report_myvoice.py "<shared notes folder>/voice-myvoice-test.md"`.
   - Present the per-engine table and per-sentence outputs in Hindi with the required sections, and revise the STT default accordingly.
   - Close with wrap_up asking for design approval.

   This follows the user's latest message "पहले voice test" and my last message: "Recording पूरी होते ही मैं अपने-आप पाँच engines चलाऊँगा: Nemotron (hi और auto), IndicConformer, Whisper (बिना prompt और prompt के साथ) और Parakeet। फिर हर वाक्य पर हर engine का output आपको दिखाऊँगा।"

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: C:\Users\Developerpc-Rahul\.claude\projects\R--R-D\698f0a4f-e358-4127-bf00-2af3baf5109c.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

### CLAUDE 2026-12-03T04:25
Terminal वाली दिक्कत ठीक कर दी है। अब आप recording शुरू कर सकते हैं।

**गड़बड़ी क्या थी:** app का terminal panel Hindi के संयुक्त अक्षर ठीक से नहीं जोड़ पाता, इसलिए वाक्य टूटे हुए दिख रहे थे। आपकी screenshot में यही दिख रहा था। पिछला recorder बंद हो चुका है। उससे कोई file save नहीं हुई, यानी शुरुआत बिल्कुल साफ़ है।

**अब क्या है:** एक छोटा recorder page है जो सिर्फ़ इसी PC पर चलता है। इसमें हर वाक्य बड़े Hindi font में साफ़ दिखता है, और मैंने screenshot लेकर जाँच लिया है कि वाक्य सही दिख रहे हैं। Mic से audio आ रहा है (EPOS PC 8 USB), file save होती है, और आवाज़ बहुत धीमी हो तो page चेतावनी देता है। यह सब test हो चुका है।

**कैसे खोलें:** यह page app के Browser pane में खुला है। मैं उसे सामने नहीं ला सका, क्योंकि इस session की window अभी खुली नहीं थी। Browser pane न दिखे तो Chrome या Edge में यह पता खोल लीजिए: http://127.0.0.1:8765/

**कैसे record करें:**
1. **"● बोलना शुरू करें"** दबाइए (या **Space**) और वाक्य बोलिए।
2. फिर **"■ रोकें और save करें"** दबाइए। Page अपने-आप अगले वाक्य पर चला जाएगा।
3. बोलते समय एक हरी पट्टी दिखती है। वह हिले तो mic आपकी आवाज़ पकड़ रहा है।
4. List में किसी भी वाक्य पर click करके उसे सुन सकते हैं या दोबारा record कर सकते हैं। **Esc** दबाने से चालू recording रद्द हो जाती है।
5. सारे वाक्य हो जाएँ तो नीचे **"पूरा हुआ — engines चलाओ"** दबाइए।

"पूरा हुआ" दबाते ही मैं अपने-आप Nemotron, IndicConformer, Whisper और Parakeet को आपकी recordings पर चलाऊँगा, और फिर हर वाक्य पर हर engine का output दिखाऊँगा।

**Suggestions:** मेरी सलाह है कि वाक्य बिल्कुल वैसे ही बोलिए जैसे आप रोज़ dictate करेंगे, सामान्य रफ़्तार और लहजे में। हर वाक्य के बाद एक बार सुनकर जाँचना ज़रूरी नहीं है। जहाँ ⚠ का निशान दिखे, सिर्फ़ उसे सुनकर देखिए।

**My inputs:**
- Page हर वाक्य के save होते ही प्रगति भी save कर लेता है। बीच में रुकना पड़े तो जितना हो चुका है वह बचा रहता है।
- Hinglish वाक्यों में English शब्द वैसे ही बोलिए जैसे आप आम तौर पर बोलते हैं, जैसे "backtest", "Sharpe ratio"। ज़्यादा साफ़ उच्चारण की कोशिश मत कीजिए, वरना test असली इस्तेमाल जैसा नहीं रहेगा।

**Research / evidence:**
- **जाँचा हुआ (verified):** page का screenshot लेकर देखा कि Devanagari सही दिख रही है। एक अलग test folder में recording, save और manifest बनाकर देखा, और मुख्य `myvoice` folder को नहीं छुआ। Page सिर्फ़ 127.0.0.1 पर चलता है। बाहर के नाम से आई request को वह मना कर देता है (403)।
- **मान लिया (assumed):** आपके browser में भी font वैसा ही दिखेगा, क्योंकि Windows में Nirmala UI font पहले से होता है।

**What's going wrong:**
- पिछली बार मैंने यह नहीं जाँचा था कि terminal Hindi ठीक से दिखाता है या नहीं। गलती मेरी थी।
- Test के दौरान कमरे की आवाज़ का peak सिर्फ़ 0.015 आया। वह शांत कमरा था, इसलिए यह ठीक है, लेकिन अगर आप mic से दूर बैठे हैं तो "आवाज़ बहुत धीमी" वाली चेतावनी आ सकती है।

**What to fix:** अभी कुछ ठीक करना बाक़ी नहीं है। अगर page न खुले या mic की पट्टी न हिले, तो मुझे बताइए।

### CLAUDE 2026-12-03T07:17
User ने सभी 13 वाक्य record करके "पूरा हुआ" दबा दिया है। अब पाँचों engines चला रहा हूँ।

### CLAUDE 2026-12-03T07:17
आपकी 13 recordings मिल गई हैं: 4 Hindi, 6 Hinglish और 3 English। किसी पर धीमी आवाज़ की चेतावनी नहीं आई। अब background में छह STT runs एक-एक करके चल रहे हैं:

- Nemotron (hi)
- Nemotron (auto)
- IndicConformer
- Whisper, बिना prompt
- Whisper, prompt के साथ
- Parakeet

Whisper सबसे धीमा है, इसलिए पूरा होने में कुछ मिनट लगेंगे। पूरा होते ही हर वाक्य पर हर engine का output और एक तुलना-table दिखाऊँगा।

**My inputs:**
- ज़्यादातर recordings 9–11 seconds की हैं, जबकि वाक्य बोलने में लगभग 4–5 seconds लगते हैं। यानी हर clip के शुरू और आख़िर में कुछ seconds चुप्पी है।
- असली dictation में भी ऐसा होता है, इसलिए test सही है।
- बस एक बात: Whisper चुप्पी में कभी-कभी ऐसे शब्द लिख देता है जो बोले ही नहीं गए। ऐसा दिखा तो नतीजों में अलग से बताऊँगा।
- hi1 (14.8 s) सबसे लंबी है, शायद उसमें बीच में रुकना पड़ा था।

**Research / evidence:**
- **Verified:** मैंने `progress.json` और `manifest.jsonl` जाँचे हैं, दोनों में 13 entries हैं।
- **Verified:** हर clip की आवाज़ का स्तर 0.068 से 0.231 के बीच है, जो पहचान के लिए काफ़ी है।

### USER 2026-12-03T07:19
recording हो गई, अब engines चलाओ

### CLAUDE 2026-12-03T07:19
Engines आपके "पूरा हुआ" दबाते ही चल पड़े थे। चार हो चुके हैं: Nemotron (hi), Nemotron (auto), IndicConformer और Whisper (बिना prompt)। अभी Whisper + prompt चल रहा है, उसके बाद Parakeet चलेगा। इसमें लगभग 2–3 मिनट और लगेंगे।

**अब तक के शुरुआती आँकड़े (अभी इन पर फ़ैसला मत कीजिए):**
- **IndicConformer:** WER 46.6 %।
- **Whisper:** WER 47.1 %।
- **यह WER क्यों ज़्यादा लग रहा है:** इसमें 3 English वाक्य भी गिने गए हैं, और ये दोनों engines English को Devanagari में लिखते हैं। इसलिए यह आँकड़ा असली पहचान की गलती से ज़्यादा दिखता है।
- **सही तुलना:** सारे runs पूरे होने पर Hindi, Hinglish और English का हिसाब अलग-अलग दूँगा। साथ में script से स्वतंत्र phCER भी होगा, जिससे पता चलता है कि शब्द सही सुना गया या नहीं, चाहे किसी भी लिपि में लिखा हो।

**Research / evidence:** ये आँकड़े run के output से लिए हैं (verified)। किस भाषा में कितनी गलती है, यह अभी नहीं निकाला है।

### CLAUDE 2026-12-03T07:24
आपकी बात नोट कर ली है। English वाक्यों को मैं आपके उच्चारण और fluency का ध्यान रखकर जाँचूँगा, और engine की ग़लती और बोलने की ग़लती को अलग-अलग गिनूँगा।

एक बात साफ़ कर दूँ: यहाँ कोई engine **train नहीं** हो रहा है। ये पहले से बने (pretrained) models हैं, और मैं सिर्फ़ यह जाँच रहा हूँ कि आपकी आवाज़ पर कौन-सा सबसे अच्छा चलता है। Training (fine-tuning) बाद में एक अलग विकल्प हो सकता है, उस पर नीचे लिखा है।

**अब तक जो दिखा:**
- **सिर्फ़ Hindi:** IndicConformer साफ़ तौर पर सबसे अच्छा है, WER 12 %। Nemotron 21 % और Whisper 33 % पर हैं। FLEURS test में भी यही क्रम आया था।
- **Hinglish:** पहचानने में तीनों engines लगभग बराबर हैं। असली फ़र्क लिपि (script) का है। सिर्फ़ Whisper + prompt English शब्दों को Latin में लिखता है (69 %), बाकी सब Devanagari में लिखते हैं।
- **English:** Parakeet सबसे अच्छा रहा। en3 लगभग बिल्कुल सही आया।
- **Recordings में आपकी तरफ़ के फ़र्क:** इनसे सभी engines पर बराबर असर पड़ा, इसलिए engines की आपसी तुलना नहीं बदलती।
  - hi1 के आख़िर में आपने अगले वाक्य के शुरू के शब्द "हमें हर हफ़्ते" भी बोल दिए।
  - en2 में सभी engines ने "transaction costs" की जगह "the transcript" सुना।
  - mx2 में "maximum down… drawdown" सुनाई दिया।

**"Fluency" के लिए मेरा विचार:** STT के बाद एक **local LLM सुधार-पास** लगाया जाए। यह पास:
- English शब्दों को Latin में लिखेगा,
- ग़लत सुने शब्द ठीक करेगा,
- दोहराए शब्द हटाएगा,
- grammar और punctuation ठीक करेगा।

आपके Ollama में qwen3:8b और gemma3:4b पहले से हैं, इसलिए यह मुफ़्त और local रहेगा। Whisper runs पूरे होते ही इसे आपकी 13 recordings पर test करूँगा।

**Suggestions:** मेरी सलाह है कि design में दो modes रखें। **"Verbatim"** mode में जो बोला वही लिखा जाए, यह recordings transcribe करने के लिए है। **"Clean"** mode में LLM से सुधरा हुआ, fluent text आए, यह notes और voice typing के लिए है।

**My inputs:**
- LLM सुधार का ख़तरा यह है कि वह कभी-कभी अर्थ बदल सकता है, जैसे "transcript" को अपने अंदाज़े से "transaction" बना दे। इसलिए Clean mode में असली transcript भी PostgreSQL में साथ save रहना चाहिए।
- आपकी English के लिए Parakeet अच्छा है। अगर ऊपर से LLM fluency ठीक कर दे, तो बोलते समय बिल्कुल सही English की ज़रूरत नहीं रहेगी।

**Research / evidence:**
- **Verified:** ऊपर के सारे नतीजे आपकी 13 recordings पर run करके मिले हैं।
- **Verified:** Ollama 0.40.19 चल रहा है और उसमें qwen3:8b और gemma3:4b हैं।
- **Assumed:** LLM कितना फ़ायदा देगा, यह test के बाद ही पता चलेगा।

**What's going wrong:**
- पिछले Whisper runs में English वाक्य भी Hindi mode में चले थे, जो Whisper के साथ नाइंसाफ़ी थी। उसे अभी दोबारा चला रहा हूँ।
- C: drive पर अब सिर्फ़ 11 GB ख़ाली है, पहले 17–19 GB था। इस पर नज़र रखनी होगी। नया कुछ भी R: पर ही रखूँगा।

**What to fix:** Whisper runs ख़त्म होते ही LLM test चलाऊँगा, और फिर पूरी तुलना के साथ नई सिफ़ारिश दूँगा।

### USER 2026-12-03T07:26
सी ड्राइव यूज़ मत करना अगर तुम्हें कुछ डाउनलोड करना है, इंस्टॉल करना है ये वाले स्पेसिफिक प्रोजेक्ट्स के लिए। अगर तुम्हें रूल्स बनाना है, हुक बनाना है तो तुम बना दो। जितनी भी चीज़ें करनी है, जितना भी करना है वो ये वाला प्रोजेक्ट जिस ड्राइव में है वही ड्राइव यूज़ करनी है या फिर वही पाथ और वही फोल्डर यूज़ करना है।

### CLAUDE 2026-12-03T07:32
C: drive वाला नियम लागू कर दिया है। इस काम का सारा scratch अब R: पर है, और नया कुछ भी C: पर नहीं जाएगा।

**क्या किया:**
- Models, venvs, test data, आपकी 13 recordings और scripts अब `R:\R&D\.scratch\voice-bench\` में हैं। C: से पुरानी copies हटा दीं, जिससे C: पर 2.4 GB ख़ाली हुआ। अब C: पर 12.6 GB ख़ाली है।
- Hugging Face, uv, pip, torch और temp, सबके cache अब `R:\R&D\.cache\` में जाते हैं।
- ये दोनों folders git में नहीं जाते, क्योंकि हर folder के अंदर अपनी `.gitignore` रखी है। Root की `.gitignore` को मैंने नहीं छुआ।
- इस काम का हर script अब `env.sh` / `env.ps1` से शुरू होता है, जो सारे cache के रास्ते R: पर set करता है।
- मैंने जाँच लिया है कि Whisper, Parakeet, IndicConformer और TTS, सब R: से बिना internet के चलते हैं।
- यह नियम memory में भी save कर दिया है, ताकि आगे के sessions भी इसे मानें।

**जो मैं नहीं कर सका:** पूरे project के लिए नियम `.claude\settings.local.json` में डालना था, लेकिन side session होने की वजह से `.claude` folder मेरे लिए बंद है। आप या main session यह file इसी text से बना सकते हैं:

```json
{
  "env": {
    "HF_HOME": "R:\\R&D\\.cache\\huggingface",
    "UV_CACHE_DIR": "R:\\R&D\\.cache\\uv",
    "UV_PYTHON_INSTALL_DIR": "R:\\R&D\\.cache\\uv-python",
    "PIP_CACHE_DIR": "R:\\R&D\\.cache\\pip",
    "TORCH_HOME": "R:\\R&D\\.cache\\torch",
    "XDG_CACHE_HOME": "R:\\R&D\\.cache"
  }
}
```

**Engines का ताज़ा नतीजा:** Whisper के निष्पक्ष runs ने तस्वीर काफ़ी बदल दी है। पूरी तुलना fluency test के बाद दूँगा, पर अभी तक की मुख्य बातें ये हैं:
- **Whisper turbo + prompt, भाषा अपने-आप पहचानने वाले mode में (auto):**
  - Hinglish पर सबसे अच्छा: WER 24 %, और 69 % English शब्द Latin में।
  - English पर भी सबसे अच्छा: WER 24 %। Parakeet का WER 32 % रहा।
  - सिर्फ़ Hindi पर कमज़ोर: WER 33 %, जबकि IndicConformer का 12 % है।
- **भाषा की पहचान:** Whisper ने 13 में से 13 clips की भाषा सही पहचानी। Hindi और Hinglish दोनों को "hi" और English को "en" बताया। इसलिए Hindi और English के लिए अलग engine अपने-आप चुना जा सकता है।
- **VAD (चुप्पी हटाना):** इससे नतीजे ख़राब हुए, इसलिए यह design में नहीं रहेगा।

अभी LLM से fluency-सुधार का test चल रहा है। उसके बाद दोनों engines के output को LLM से मिलाने वाला (fusion) test चलेगा: Hindi शब्द IndicConformer से और English शब्द Whisper से।

**Suggestions:** मेरी सलाह है कि ऊपर वाली settings file main session से बनवा लें, ताकि बाकी sessions (जैसे brain collector) भी R: पर ही download करें।

**My inputs:** brain collector भी Parakeet और Whisper turbo इस्तेमाल करता है, और वे C: के default cache में हैं (कुल लगभग 2.6 GB)। वे उस session के हैं, इसलिए मैंने उन्हें नहीं हटाया, सिर्फ़ R: पर copy किया है। Settings लगने के बाद C: वाली copies हटाई जा सकती हैं।

**Research / evidence:**
- Verified: copy के बाद सारे models R: से बिना internet के load हुए।
- Verified: C: से 2.44 GB ख़ाली हुआ।

**What's going wrong:**
- uv का पुराना cache (10.7 GB) और pip का cache (2.2 GB) अब भी C: पर हैं। ये बाकी projects के साथ साझा हैं, इसलिए मैंने इन्हें नहीं छुआ।
- `.claude` folder को लेकर पहले से तय था कि वह मेरी पहुँच में नहीं होगा। इसलिए project-wide नियम आपके हाथ से ही लगेगा।

**What to fix:**
1. `settings.local.json` जोड़ना।
2. brain के scheduled task में भी `HF_HOME` R: पर set करना।

### CLAUDE 2026-12-03T07:33
Cleanup test पूरा हो गया। अब fusion test चला रहा हूँ।

### CLAUDE 2026-12-03T07:33
Fluency-सुधार वाला test (local LLM से) पूरा हो गया है। अभी आख़िरी test चल रहा है: IndicConformer के Hindi शब्द और Whisper के English शब्द, दोनों को LLM से मिलाकर एक साफ़ वाक्य बनाना। इसके पूरा होते ही सारे नतीजों की तुलना और नई सिफ़ारिश एक साथ दूँगा।

### CLAUDE 2026-12-03T07:36
आपकी आवाज़ पर सारे tests पूरे हो गए। इनमें कोई engine train नहीं हुआ, सिर्फ़ पहले से बने models को जाँचा गया। मुख्य नतीजे:

| Pipeline | Hindi WER | Hinglish WER / English शब्द Latin में | English WER | 10 s clip में लगने वाला समय |
|---|---|---|---|---|
| IndicConformer | **12 %** | 46 % / 0 % | — | 0.5 s |
| Nemotron (auto) | 21 % | 54 % / 0 % | 41 % | 1.2 s |
| **Whisper turbo (auto) + prompt** | 33 % | **24 % / 69 %** | **24 %** | 7 s |
| Parakeet (English) | — | — | 32 % | 0.3 s |
| IndicConformer + Whisper → **qwen3:8b fusion** | **11 %** | 44 % / 12 % | **22 %** | 7 s + 7 s |
| STT → gemma3:4b से सुधार | 33 % | 51 % | 89 % | — |

**Fluency पर क्या सीखा:**
- **gemma3:4b ख़तरनाक निकला।** एक Hindi वाक्य को Russian में बदल दिया, English को Hindi में अनुवाद कर दिया, "आधा कर दो" को "बढ़ा दो" कर दिया, और एक जगह अपनी तरफ़ से "पोर्टफोलियो की निगरानी" जोड़ दिया। Trading notes के लिए यह स्वीकार्य नहीं है।
- **qwen3:8b fusion सबसे संतुलित रहा।** Hindi और English दोनों में सबसे अच्छा नतीजा दिया, और "रणनीतियों", "आधा", "walk-forward" जैसे शब्द ठीक कर दिए। फिर भी Hinglish में English शब्द ज़्यादातर Devanagari में ही छोड़े।
- **आपकी English की fluency:** Whisper और fusion ने grammar ठीक-ठाक संभाल लिया, जैसे "this week's" और "shows… disappears"। लेकिन सभी engines ने "bank nifty futures" को "back nifty feature" और "transaction costs" को "transcript" सुना। ऐसी ग़लतियाँ सिर्फ़ trading शब्दों की एक सूची (glossary) से ठीक होंगी।
- **भाषा अपने-आप पहचानना:** Whisper ने 13 में से 13 clips सही पहचानीं। Hindi और Hinglish दोनों "hi" आए, English "en"।

**Suggestions:** मेरी सिफ़ारिश यह है:
- **Voice typing और notes के लिए:** Whisper turbo (auto) + prompt को default रखें, और साथ में trading शब्दों की glossary जोड़ें।
- **"Hindi-heavy" mode के लिए:** IndicConformer + Whisper से qwen3:8b fusion, जो एक hotkey से चुना जा सके।
- **Recordings transcribe करने के लिए:** हमेशा बिना बदलाव वाला verbatim output।
- LLM से सुधरा text अलग column में save हो, और असली transcript भी PostgreSQL में साथ रहे।

**My inputs:**
- Accuracy आपकी प्राथमिकता है, इसलिए 7 s का इंतज़ार चल जाएगा। फिर भी 10 s बोलने के बाद 7–14 s रुकना voice typing में भारी लग सकता है।
- एक ज़रूरी सवाल: आपके एक message में English शब्द Devanagari में थे ("स्क्रीनशॉट"), दूसरे में Latin में ("engines")। इसी पर engine का चुनाव टिका है। सवाल नीचे के box में है।

**Research / evidence:**
- **Verified:** सारे आँकड़े आपकी 13 recordings पर run करके मिले हैं। पूरी report हर वाक्य के output के साथ shared notes में `voice-myvoice-test.md` में है।
- **Assumed:** 13 वाक्य छोटा sample है। ±5–10 % का फ़र्क संयोग से भी आ सकता है।

**What's going wrong:**
- English वाक्यों के reference सही नहीं हैं, क्योंकि आपने कुछ जगह अलग शब्द बोले, जैसे "transcript" और "maximum down drawdown"। इसलिए English के absolute आँकड़े थोड़े ज़्यादा दिखते हैं। Engines का आपसी क्रम इससे नहीं बदलता।
- मेरी पिछली सिफ़ारिश थी कि Nemotron default रहे। आपकी आवाज़ पर वह किसी भी भाषा में सबसे आगे नहीं रहा, इसलिए वह सिफ़ारिश बदल रहा हूँ।

**What to fix:**
1. English शब्दों की लिपि तय करें (box में सवाल है)।
2. Glossary बनाएँ: bank nifty, transaction costs, brokerage जैसे शब्द।
3. LLM के लिए सिर्फ़ qwen3:8b रखें, gemma नहीं।
4. Design मंज़ूर होने पर code `R:\R&D\tools\voice\` में और data `R:\R&D\voice-data\` में रहेगा।

### USER 2026-12-03T08:55
इसके लिए यूआई पे ये ऑप्शन दे देना, ये यूज़र सिलेक्शन बेस्ड रहेगा। तो और हाँ, और एक चीज़ के ऑटो डिटेक्ट करके अगर ज़्यादातर चीज़ें हिंदी में ही आ रही है और इंग्लिश बहुत ही ज़्यादा गड़बड़ी हो रही है तो उसे देवनागरी में रखना, और अगर इंग्लिश थोड़ी सही है 50-50 वाले केस है तो उसे लैटिन में रखना। इसके अलावा तुम्हारे कुछ सजेशंस है, सुझाव है या फिर इम्प्रूवमेंट पॉइंट्स है तो वो भी बता दो, उस पर भी हम एक बार चेक कर लेते हैं और क्या प्रोज कॉन्स है सारी चीज़ें हम

### CLAUDE 2026-12-03T08:55
तय हुआ: UI में **लिपि के तीन विकल्प** रहेंगे: **Latin / Devanagari / Auto**। Auto आपके बताए नियम पर चलेगा।

## Auto mode कैसे काम करेगा
हर वाक्य पर दो engines चलेंगे:
- **IndicConformer**, जो Hindi शब्दों में सबसे अच्छा है।
- **Whisper + prompt**, जो English शब्द Latin में देता है और हर शब्द के साथ यह भी बताता है कि उसे उस शब्द पर कितना भरोसा है (confidence)।

फिर हर वाक्य पर यह फ़ैसला होगा:

| हालत | नतीजा |
|---|---|
| English शब्द कम हैं (< 30 %), **या** Whisper को उन पर भरोसा कम है (औसत < 0.6) | **Devanagari**: पूरा IndicConformer वाला वाक्य |
| English शब्द ठीक-ठाक हैं (लगभग 30 % या ज़्यादा, 50-50 वाले case) **और** भरोसा अच्छा है | **Latin**: Hindi शब्द IndicConformer से, English शब्द Whisper से |
| कोई एक English शब्द ही संदिग्ध है | सिर्फ़ वही शब्द Devanagari में रहेगा, बाकी Latin में |

ये सीमाएँ (30 %, 0.6) अभी मेरा अंदाज़ा हैं। आपकी अगली 30–50 recordings से इन्हें ठीक करेंगे।

## सुझाव, फ़ायदे और नुक़सान

| # | सुझाव | फ़ायदा | नुक़सान |
|---|---|---|---|
| 1 | **Trading शब्दों की glossary** (bank nifty, brokerage, transaction costs…), जो Whisper prompt और सुधार दोनों में इस्तेमाल हो | आपकी आवाज़ पर जो शब्द हर engine ने ग़लत सुने, वे ठीक होंगे | सूची हाथ से बनानी और बढ़ानी पड़ेगी |
| 2 | **आपके सुधारों से सीखना**: paste करने से पहले आप जो text ठीक करें, वह PostgreSQL में जाए और अपने-आप replacement list बने | समय के साथ आपकी आवाज़ पर accuracy बढ़ती जाएगी, बिना training के | शुरू में फ़ायदा कम; ग़लत सुधार भी सीख सकता है, इसलिए list आपकी नज़र से गुज़रे |
| 3 | **Paste से पहले छोटी preview window** (Enter = paste, Esc = रद्द) | ग़लत text सीधे किसी app में नहीं जाएगा | हर बार एक key ज़्यादा दबानी होगी; इसे बंद करने का विकल्प रहेगा |
| 4 | **दो modes: Verbatim / Clean**। Clean में qwen3:8b से fluency सुधरेगी; gemma3:4b नहीं, क्योंकि उसने अर्थ बदला था | आपकी English और Hindi दोनों साफ़ और fluent रूप में आएँगी | 7 s ज़्यादा लगेंगे; LLM कभी अर्थ बदल सकता है, इसलिए असली text हमेशा साथ save रहेगा |
| 5 | **बाद में अपनी आवाज़ पर fine-tuning**: लगभग 1–2 घंटे की सुधारी हुई recordings जमा होने पर Whisper turbo को आपकी आवाज़ पर train करना | उच्चारण से जुड़ी ग़लतियाँ सबसे ज़्यादा घटेंगी | CPU पर training धीमी होगी (घंटों से दिनों तक); अभी के लिए जल्दबाज़ी है |
| 6 | **Push-to-talk** (key दबाए रखो), अपने-आप रिकॉर्डिंग शुरू/बंद करने वाला VAD नहीं | test में VAD से नतीजे ख़राब हुए थे; ग़लती से record होने का डर नहीं | key दबाए रखनी पड़ेगी |
| 7 | **Private mode toggle** | संवेदनशील बातें DB में save नहीं होंगी | उस दौरान का इतिहास नहीं रहेगा |
| 8 | **संख्याओं का format**: "बारह प्रतिशत" → 12 %, "one point eight" → 1.8 | Trading notes में संख्याएँ सही रूप में आएँगी | नियम हाथ से बनाने होंगे |

**Suggestions:** मेरी सलाह है कि **Phase 1** में ये सब हो:
- Voice service
- Auto / Latin / Devanagari option
- Glossary (#1)
- Preview window (#3)
- Verbatim mode
- PostgreSQL storage
- Tray, CLI और web UI

**Clean mode (#4)** और **सुधारों से सीखना (#2)** Phase 2 में आएँ। Fine-tuning (#5) तभी करें जब data जमा हो जाए।

**My inputs:**
- Auto mode में हर वाक्य पर दो engines चलेंगे, यानी 10 s बोलने पर लगभग 7–8 s इंतज़ार। आपने कहा था कि speed से फ़र्क नहीं पड़ता, फिर भी यह ध्यान में रहे।
- सबसे बड़ा असली सुधार #2 और #5 से आएगा, क्योंकि आपकी गलतियाँ उच्चारण से जुड़ी हैं (back nifty, transcript)। कोई भी तैयार model इन्हें अपने-आप नहीं पकड़ेगा।

**Research / evidence:**
- **Verified:** Whisper हर शब्द के साथ उस पर अपना भरोसा (word confidence) देता है। यह faster-whisper की `word_timestamps` सुविधा से मिलता है।
- **Verified:** भाषा की पहचान 13 में से 13 सही रही, और qwen3:8b और gemma का फ़र्क test में दिखा।
- **Assumed:** Auto mode की सीमाएँ अभी test नहीं हुई हैं।

**What's going wrong:**
- Auto mode का नियम सिर्फ़ 13 वाक्यों के अनुभव पर टिका है। शुरुआत में कुछ वाक्यों में लिपि ग़लत चुनी जा सकती है।
- हर फ़ैसले का कारण (English का हिस्सा, भरोसा) DB में log होगा, ताकि सीमाएँ बाद में ठीक की जा सकें।

**What to fix:**
1. Design पर आपकी मंज़ूरी चाहिए (सवाल नीचे के box में है)।
2. Glossary के पहले 30–50 शब्द आप बताइए, या मैं `kb/` से निकालकर आपको दिखाऊँ।
3. `.claude\settings.local.json` वाली R: settings अब भी बाक़ी हैं।

### USER 2026-12-03T08:56
पहले सुझाव discuss

### CLAUDE 2026-12-03T08:58
आपके फ़ैसले नोट कर लिए हैं। Preview पर मेरा सुझाव और अपडेट किया हुआ Phase 1 scope नीचे है।

## Preview पर मेरा सुझाव
इसे **setting** बना देते हैं, जिसके तीन विकल्प हों: **हमेशा / सिर्फ़ Clean mode में / कभी नहीं**। मेरी सलाह है कि **शुरू के 2–4 हफ़्ते "हमेशा"** रखें। कारण:
- **सुधारों से सीखना** (जो आपने चुना है) preview window से ही चलता है। जो शब्द आप वहाँ ठीक करेंगे, वही नियम बनेगा। Preview बंद रहेगा तो tool कुछ नहीं सीख पाएगा।
- अगर किसी हफ़्ते में ज़्यादातर वाक्य बिना बदलाव के paste हो रहे हों, तो tool ख़ुद सुझाव देगा कि अब "सिर्फ़ Clean mode" पर चले जाइए।

Preview window में ये सुविधाएँ होंगी:
- **Enter** = paste, **Esc** = रद्द।
- **Tab** से Verbatim और Clean text के बीच बदल सकेंगे, ताकि अगर LLM ने अर्थ बदल दिया हो तो असली text तुरंत चुन सकें।
- जो शब्द tool ने बदले हैं या जिन पर उसे कम भरोसा है, वे रंग से अलग दिखेंगे।

## Phase 1 का scope (अपडेट)
- **Voice service:** R: पर, सिर्फ़ इसी PC पर (127.0.0.1)।
- **STT:** Whisper से भाषा की पहचान। Hindi के लिए IndicConformer + Whisper + prompt, English के लिए Whisper (en)।
- **लिपि:** Latin / Devanagari / Auto, जो UI से चुना जाए।
- **Clean mode:** qwen3:8b से fluency सुधार। असली text हमेशा साथ save होगा।
- **Glossary:** शुरुआती सूची `kb/` से निकालूँगा और आपकी मंज़ूरी के बाद लागू करूँगा।
- **सुधारों से सीखना:** preview में आपके बदलाव DB में जाएँगे, और replacement नियम आपकी मंज़ूरी से लागू होंगे।
- **Recording और सुविधाएँ:** push-to-talk, preview window, private mode, संख्याओं का format।
- **TTS:** Supertonic 3 से report पढ़कर सुनाना।
- **Storage:** PostgreSQL का `voice` schema। Audio files R: पर रहेंगी।
- **इस्तेमाल के तरीके:** tray + hotkeys, CLI, web UI।
- **बाद के लिए:** fine-tuning (जब 1–2 घंटे की सुधारी हुई recordings जमा हो जाएँ) और अपनी आवाज़ का clone।

**Suggestions:** मेरी सलाह है कि Phase 1 को दो हिस्सों में दें:
- **1a:** service, STT, DB, CLI और tray। इससे voice typing तुरंत चालू हो जाएगी।
- **1b:** Clean mode, सुधारों से सीखना, web UI और TTS।

इससे आप पहले हफ़्ते से tool इस्तेमाल कर सकेंगे।

**My inputs:**
- Clean mode Phase 1 में आने से हर वाक्य पर 7 s और लगेंगे, कुल मिलाकर 10 s बोलने पर लगभग 15 s इंतज़ार। अगर यह भारी लगे, तो Clean mode को तब तक बंद रखा जा सकता है जब तक इसकी ज़रूरत न हो।
- Ollama आपके दूसरे project के folder से चलता है। अगर वह बंद हो तो Clean mode नहीं चलेगा और Verbatim अपने-आप चलेगा।

**Research / evidence:** मंज़ूरी से पहले अपनाने की कोई नई चीज़ नहीं है। सारी जानकारी पिछले tests से है (verified)।

**What's going wrong:** Scope काफ़ी बड़ा हो गया है। एक साथ सब बनाने से पहला काम करता हुआ version देर से मिलेगा। इसी वजह से 1a/1b वाला बँटवारा सुझाया है।

**What to fix:** Code और data की जगहें (`R:\R&D\tools\voice\` और `R:\R&D\voice-data\`) मंज़ूरी के साथ पक्की हो जाएँगी।

### USER 2026-12-03T09:42
हाँ, बनाओ

### CLAUDE 2026-12-03T09:44
Now the core modules: config, text helpers and the STT pipeline.

### CLAUDE 2026-12-03T09:46
Pipeline लिख दी है। अब इसे आपकी 13 recordings पर तीनों लिपि-modes में test कर रहा हूँ।

### CLAUDE 2026-12-03T09:52
Service और CLI तैयार हैं। अब इन्हें आपकी एक recording पर test कर रहा हूँ।

### CLAUDE 2026-12-03T09:59
**Phase 1a बन गया है और अभी आपके PC पर चल रहा है।** Tray icon taskbar के कोने में है। इसे बनाते समय कुछ भी commit नहीं किया गया।

## कैसे आज़माएँ
1. Notepad या कोई भी app खोलिए।
2. **F9 दबाए रखिए**, बोलिए, फिर छोड़ दीजिए। लगभग 7–8 s बाद preview window खुलेगी।
3. Preview window में ये keys काम करती हैं:
   - **Enter**: text app में paste हो जाएगा।
   - **Tab**: English शब्द Latin ↔ देवनागरी में बदलेंगे।
   - **Esc**: रद्द।
   - आप text को paste से पहले ठीक भी कर सकते हैं। ये सुधार save होंगे, ताकि बाद में tool इनसे सीख सके।
4. **F10 दबाए रखें**: बोली गई बात `R:\R&D\voice-data\notes\2026-12-03.md` में note के रूप में जुड़ जाएगी।
5. Tray icon पर **right-click** करके ये settings बदल सकते हैं: लिपि (Auto / Latin / देवनागरी), preview (हमेशा / सिर्फ़ Clean / कभी नहीं), private mode।

Icon का रंग हाल बताता है: स्लेटी = तैयार, लाल = record हो रहा है, पीला = text बन रहा है।

## क्या बना
- **Code:** `R:\R&D\tools\voice\`, साथ में [README](tools/voice/README.md)। Venv भी R: पर है।
- **Data:** `R:\R&D\voice-data\`, जिसे git ignore करता है।
- **STT pipeline:** Whisper भाषा पहचानता है। Hindi शब्द IndicConformer से आते हैं, English शब्द Whisper से, और दोनों को आवाज़ के हिसाब से शब्द-दर-शब्द मिलाया जाता है।
- **आपकी 13 recordings पर नतीजा (Auto mode):**
  - Hindi: **12 %** WER
  - Hinglish: **25 %**
  - English: **22 %**

  ये हर अकेले engine से बेहतर या बराबर हैं। Auto ने 13 में से 13 वाक्यों में सही लिपि चुनी।
- **CLI:** `voice transcribe <file>` (लंबी files pause पर टुकड़ों में कटती हैं), `voice search`, `voice status`, `voice settings`।
- **PostgreSQL:** `voice` schema पहली बार जुड़ने पर अपने-आप बन जाएगा।

**Suggestions:** आज 15–20 बार F9 इस्तेमाल करके देखिए, और जो गड़बड़ दिखे वह बताइए। उसके बाद Phase 1b बनाऊँगा:
- Clean mode (qwen3:8b)
- Report पढ़कर सुनाना (Supertonic 3)
- Web UI
- आपके सुधारों से replacement नियम
- संख्याओं का format

**My inputs:**
- **DB अभी नहीं जुड़ा है।** `brain/.env` मौजूद नहीं है और `DATABASE_URL` कहीं set नहीं है। तब तक हर record `voice-data\spool.jsonl` में सुरक्षित जा रहा है। आप `R:\R&D\tools\voice\.env` में यह एक line ख़ुद लिखिए, password मैं न देखूँगा न माँगूँगा:
  ```
  VOICE_DATABASE_URL=postgresql://[REDACTED-url-password]@localhost:5432/trading_brain
  ```
  अगली बार service शुरू होने पर spool का सारा data DB में चला जाएगा।
- **Tray अपने-आप शुरू नहीं होता।** PC restart के बाद README वाला command चलाना होगा। Windows के Startup में डालने के लिए C: पर एक छोटा shortcut बनाना पड़ेगा, इसलिए आपसे पूछे बिना नहीं डाला।

**Research / evidence:**
- **Verified:**
  - Pipeline आपकी recordings पर चलाकर नापी गई।
  - CLI से transcription और spool में save, दोनों test किए।
  - Preview window, Tab से लिपि बदलना, Enter, और Hindi clipboard test किए।
  - Tray बिना console के चलता है, और दूसरी बार चालू करने पर ख़ुद मना कर देता है।
- **Test नहीं किया:**
  - असली F9 दबाकर किसी app में paste, ताकि मैं आपके keyboard और खुले apps में दख़ल न दूँ।
  - DB में लिखना, क्योंकि password नहीं है।

**What's going wrong:**
- Paste उन windows में काम नहीं करेगा जो admin के रूप में चल रही हों। यह Windows की सीमा है।
- "podcast", "transcript", "knowledge" जैसे कुछ English शब्द अभी भी देवनागरी में आ सकते हैं। Glossary और आपके सुधारों से यह घटेगा।
- Test के दौरान WebView2 का एक error आया था, जिसकी वजह पिछली test run का बचा हुआ process था। उसे हटाने के बाद tray साफ़ चल रहा है।

**What to fix:**
1. `.env` में DB की line जोड़िए।
2. F9 और F10 आज़माइए।
3. Glossary के लिए शब्द बताइए, या मैं `kb/` से निकालकर दिखाऊँ।
4. `.claude\settings.local.json` वाली R: settings अब भी बाक़ी हैं (main session या आप)।

### CLAUDE 2026-12-03T10:20
Tech-radar session का एक संदेश आया है। यह सिर्फ़ जानकारी के लिए है, इसमें मुझे कुछ करना नहीं है:

- **Shared STT benchmark** अब `brain/` में बन गया है। उसमें voice_en, voice_hi और voice_hinglish के test हैं, और हमारा phCER, enLat% और EcoQoS वाला सुधार भी शामिल है।
- **Private recordings:** आपकी 13 recordings उसमें "private-voice" set के रूप में `.scratch\voice-bench` से पढ़ी जाती हैं और PC पर ही रहती हैं।
- **Voice baselines अभी नहीं चल सकते।** इसके लिए brain के venv में faster-whisper और sherpa-onnx install करने होंगे, और वह session इसके लिए आपकी मंज़ूरी का इंतज़ार कर रहा है।
- **Whisper model का ठिकाना बदला है।** `mobiuslabsgmbh/faster-whisper-large-v3-turbo` अब दूसरे नाम (`dropbox-dash/…`) पर redirect होता है। Voice tool पर अभी इसका कोई असर नहीं है, क्योंकि model R: के cache में पहले से है और बिना internet के load होता है। असर सिर्फ़ तब पड़ेगा जब cache साफ़ करके model दोबारा download करना हो। तब मैं नया नाम config में डाल दूँगा।

**What's going wrong:** आपकी recordings `.scratch` folder में हैं, जो एक अस्थायी scratch जगह है। अगर कभी `.scratch` साफ़ किया गया, तो benchmark का private-voice set भी मिट जाएगा। Phase 1b में इन्हें `voice-data\eval\` में ले जाने का सुझाव है, और तब tech-radar session को नया path बता दूँगा।

बाकी स्थिति पहले जैसी है: Phase 1a चल रहा है, और Phase 1b आपके F9 test के बाद शुरू होगा।

### USER 2026-12-04T16:01
पहले कुछ ठीक करना है

### CLAUDE 2026-12-04T16:01
आप क्या ठीक करवाना चाहते हैं, यह अभी नहीं लिखा है। बता दीजिए कि कहाँ गड़बड़ दिखी: F9 / preview / paste, गलत शब्द या लिपि, धीमापन, या कुछ और। साथ में एक उदाहरण दे दें, जैसे "मैंने X बोला, Y आया", तो मैं सीधे वहीं से शुरू करूँगा।

इस बीच दो नई बातें सामने आई हैं, जिनका असर इस tool पर पड़ता है:

- **Web UI की जगह बदल गई है।** आज का नया project नियम (CLAUDE.md) कहता है कि हर page एक ही web app `webapp/` में बनेगा, जो 127.0.0.1:8765 पर चलता है। अलग port पर कोई नई site नहीं बनेगी। इसलिए Phase 1b का web UI अलग से नहीं बनेगा, बल्कि उसी web app में एक "Voice" page होगा।
  - Voice service (127.0.0.1:8770) सिर्फ़ अंदरूनी API है, कोई site नहीं। फिर भी अगर आप चाहें तो उसे भी web app के अंदर ले जा सकते हैं।
- **Ollama अभी इस PC पर नहीं है।** memory note के मुताबिक़ आपने उसे हटाकर `R:\ollama` में नए सिरे से लगाने का फ़ैसला किया है। तब तक Clean mode (qwen3:8b से fluency सुधार) नहीं चल पाएगा। Phase 1a के बाकी हिस्से (F9, F10, preview, Auto लिपि) Ollama के बिना चलते हैं, उन पर इसका कोई असर नहीं है।

**What's going wrong:** Phase 1b की योजना में web UI अलग बनना था और Clean mode Ollama पर चलना था। ऊपर की दोनों बातों के बाद ये दोनों हिस्से नए नियम और नए Ollama setup के हिसाब से दोबारा तय करने होंगे।
