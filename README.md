# Claude session discussions (Rahul's projects)

हर Claude Code बातचीत का रिकॉर्ड, project के हिसाब से। यह repo रोज़ अपने-आप अपडेट होता है।

| Folder | क्या है |
|---|---|
| [sessions/](sessions/INDEX.md) | **यहीं से पढ़ें।** हर session की पढ़ने लायक Markdown (सिर्फ़ आपकी और Claude की बातें), project के हिसाब से। Keys, tokens, passwords और e-mail `[REDACTED-...]` से छिपे हैं। |
| `conversation-log/backup/` | R&D project के logger के raw transcripts (`.jsonl`, subagents और screenshots के साथ), 7 दिसंबर 2026 तक |
| `session-export-*/` | Claude app से export किए गए 5 sessions (raw `.jsonl`) |
| [tools/sync_sessions.py](tools/sync_sessions.py) | `sessions/` बनाने वाली script |

**रोज़ का क्रम:** 15:50 पर Windows task `Claude Session Sync 3:50PM` `tools/sync_sessions.py` चलाता है (सिर्फ़ `R:\PersonalProject\*`,
`R:\R&D` और `R:\ollama` के sessions; F: के office/shared projects, temp folders और automated teacher calls नहीं)। 16:00 पर
`Claude Auto-Push GitHub 4PM` इसे commit करके GitHub (RVarlekar) पर push करता है।

**Public repo:** 7 दिसंबर 2026 को raw files की जाँच में कोई असली key या password नहीं मिला (जो मिले वे placeholders और test
fixtures थे)। फिर भी raw files redacted नहीं हैं: उनमें Windows username, file paths और tool outputs हैं।

---

## पूरी तस्वीर (7 दिसंबर 2026 की समीक्षा)

### मशीन
i7-14700K, 32 GB RAM, **NVIDIA GPU नहीं** (Intel UHD 770)। इसलिए Ollama CPU पर चलता है; 7B से बड़े model का fine-tune इस PC पर
practical नहीं (Colab/Kaggle चाहिए)। नियम: **C: पर कुछ नहीं**, सब R: पर।

### 1. Central Ollama: `R:\ollama` (git, commit `65f598e`, remote नहीं)
- सारे projects का एक Ollama: `app\` (v0.40.21), `models\` (20 models), `modelfiles\` (custom models की recipes), `weights\`
  (3 fine-tuned models, git से बाहर), `config\ollama.env` (सिर्फ़ 127.0.0.1, एक समय में एक model), `setup\` (Windows/Linux/Mac)।
- `brain\AGENTS.md` + `brain\memory\`: हर local agent के लिए global निर्देश और memory (Claude के CLAUDE.md जैसा)।
- Launchers: `scripts\claude-local.ps1` (Claude Code + `coder-32k`), `aider-local.ps1` (`qwen3-coder:30b`), `ollama-start.ps1`
  (login पर startup shortcut से)।
- Speed (इसी PC पर): 0.8b/1.5b ~50 tok/s; 7b 11 tok/s; `qwen3-coder:30b` 18 tok/s (MoE)।

### 2. Teacher-student (Claude = teacher, Ollama = student) — दो जगह
- **R&D trading brain (`brain think`, रोज़ 22:00):** Ollama `qwen3:8b` KB items को keep/junk करता है; Claude CLI
  (`claude -p --tools "" --json-schema`) हर फ़ैसला जाँचता है; दोनों अटकें तो सवाल "Questions for you" page पर, और **आपका जवाब अंतिम**।
  Calibration phase: green (95%+ तीन हफ़्ते) → 20% audit, yellow → 50%, red → 100%। लक्ष्य: "Ollama Claude से सीखकर self-independent बने"।
- **CodexArix editor (`/grade`, 👎):** Claude grade + lesson देता है, lessons मिलते-जुलते सवालों पर student के prompt में जाते हैं
  (`nomic-embed-text`, threshold 0.8)। 20-task eval: 7B 13→15/20 lessons से। `main` में merge, GitHub पर push नहीं।
- सावधानियाँ जो दोनों में मानी गईं: Ollama ख़ुद train नहीं करता (LoRA → GGUF → Modelfile `ADAPTER`); पहले eval set; Claude के
  outputs पर model train करने से पहले Anthropic Terms देखना; पहले prompt/few-shot से "सीखना"।

### 3. R&D trading brain: `R:\R&D`
- Collector (गुरुवार 20:30) → `kb/`; Claude research run (गुरुवार 22:30); judge + learner (F1 gate); gold set (40 items, आपके labels);
  PostgreSQL `trading_brain` (pgvector); web app `127.0.0.1:8765`; voice tool; tech radar और shared benchmark।
- **Idea lab (`brain lab`):** NSE data Upstox से (`R:\R&D\market`, 2010 से); I0001 momentum drawdown (33–42%) पर fail।

### 4. MoneyControl NSE research lab: `R:\PersonalProject\MoneyControl-lab` (branch `research/nse`)
- अलग SQLite DB (`lab/nse.db`, Nifty 100, 2012–2026), `lab/run.py` से हर test logged; design (Nov 2021–Oct 2024) / blind
  (Nov 2024–आज) / sealed (2014–Oct 2021, हर idea एक बार)।
- पहले 7 experiments: कोई पास नहीं; momentum सबसे पास (₹10 लाख पर +1.97%, PF 1.13); charges सबसे बड़ी रुकावट।

**दो labs:** R&D का `brain lab` (Upstox data, 2010 से, 3,590 शेयर) और MoneyControl का lab (Yahoo, Nifty 100)। दोनों ने अलग-अलग
momentum को fail पाया। आगे इन्हें एक data source और एक log पर लाना एक खुला फ़ैसला है।

### आपकी काम करने की पसंद (सारे sessions से)
- जवाब हिंदी में, technical शब्द English में; discussion के जवाब के आख़िर में: Suggestions / My inputs / Research-evidence /
  What's going wrong / What to fix।
- पहले चर्चा, फिर build; options के साथ एक सिफ़ारिश; उदाहरण के आँकड़े "उदाहरण" लिखकर।
- सब free और local; paid service सिर्फ़ आपकी मंज़ूरी से; keys आप ख़ुद `.env` में डालते हैं; असली पैसा नहीं, पहले paper।
- Fixed lists नहीं, "self-learning, self-updating" tools।
