# Teacher-student: Claude grades Ollama, Ollama learns

session `d6f120b7-178e-4271-9349-e728f6add068` | 2026-12-05T04:36 -> 2026-12-05T10:20 (UTC) | 29 messages

### USER 2026-12-05T04:36
Background (from the session that started this one):
Codexarix Code is a fork of Code - OSS at `R:\PersonalProject\codexarix-editor` (v1.142.0). Its assistant, Codexarix AI (`extensions/codexarix-ai/`), runs only locally through Ollama (default `http://127.0.0.1:11434`, models `qwen3-coder:30b` / `gemma3:4b` / `qwen2.5-coder:1.5b`). The product promises privacy: no telemetry, and code never leaves the PC. `origin/main` (`addf8c30035`) now has project instructions, memory, a local feedback log, a workspace code index (RAG) and a separate participant per chat mode, from an earlier session. The installed app still needs a new release build to get them, and the 30B model has not been tested with memory. This new session is for the user's teacher–student idea: Claude grades the local model's answers, and the local model improves from that.

Task:
Discussion-first session with the user (they write in Hindi; reply in Hindi, keep code identifiers in English). Make no code changes until the user picks a design.

The user's idea: Codexarix AI's local Ollama model answers, Claude checks how right or wrong each answer is, and the Ollama model keeps getting trained on that. Their message literally says "student = Claude Code, teacher = Ollama", but what they describe is Claude grading Ollama's responses and Ollama learning, so in practice Claude is the grader and Ollama the learner. Confirm this with them first, in one line.

First read what already exists on `main` from the earlier session: project instructions, memory (`/remember`, `/forget`, 👎 → memory), the local feedback log, the workspace code index (RAG, `codexarix_searchCode`) and the per-mode chat participants, all in `extensions/codexarix-ai/`. The feedback log and memory are the natural place to collect graded examples.

Points to raise with the user (the parent session already told them these briefly; go into detail):
1. Privacy: the product promises code never leaves the PC and has no telemetry. Sending prompts, code or Ollama answers to Claude breaks that. So grading must be opt-in and off by default, with a clear notice, or limited to the developer's own or synthetic/open-source tasks.
2. Terms: Anthropic's terms restrict using Claude's outputs to build or train competing AI models. Training a local model on Claude's grades or corrections may fall under that. Tell the user to check the current terms before building the training part; don't present this as legal advice.
3. Ollama does not train models; it only runs them. "Keeps training" really means: collect graded examples → periodically fine-tune offline (LoRA, e.g. Unsloth / Axolotl / llama.cpp tools) on a suitable GPU → export a GGUF or adapter → load it in Ollama with a Modelfile (`ADAPTER`) as a new model tag → compare it against the old one → switch only if it is better, keeping the base model as a fallback. Start with a small model (for example `qwen2.5-coder:1.5b`, or 7B or below), not `qwen3-coder:30b`. Ask about the user's GPU and VRAM.
4. First build a fixed local evaluation set and a scoring script, so every trained model is measured before it replaces the old one. Without this, "learning" can quietly make the model worse.
5. Cheaper wins come before weight training: put graded corrections into memory, RAG or few-shot examples. Free local signals (tests, type-check, lint, whether the user accepted or undid an edit) should count as grades alongside Claude's.
6. Data format: store prompt, answer, grade, reasons and corrected answer, so it can be used for SFT on corrected answers or DPO on good/bad pairs. Also cover dedup, secret scrubbing and API cost limits.

Once the user decides, implement in this worktree in phases, most likely: (a) collecting and grading examples into a local dataset, with opt-in, (b) the eval set and scoring, (c) an offline fine-tune → Ollama import script. Follow the repo's CLAUDE.md (tabs, nls-localized strings, disposables), add targeted tests, commit to this branch and report what changed.

Shared notes folder for this group of sessions (outside the repo; read siblings' notes there, leave hand-over notes or large findings there instead of pasting them into messages): C:\Users\Developerpc-Rahul\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_97c25bf6-0494-4257-b50e-43a46ed7b81d

### CLAUDE 2026-12-05T04:37
**पहले एक बात पक्की कर लें:** आपने लिखा "student = Claude Code, teacher = Ollama"। पर आप जो बता रहे हैं उसमें **Claude जवाब जाँचता है (grader/teacher) और Ollama सीखता है (student)**। मैं इसी हिसाब से चल रहा हूँ, सही है न?

## अभी `main` पर क्या बना हुआ है
- **Feedback log:** 👍/👎 देने पर एक line `globalStorage/feedback.jsonl` में लिखी जाती है। उसमें `time`, `kind`, `command`, `model`, `prompt` और `answer` होते हैं, हर एक अधिकतम 4000 chars ([memory.ts:156](src/memory.ts:156), [projectContext.ts:147](src/projectContext.ts:147))। Setting है `codexarix.ai.feedback.log`।
- **Memory:** `/remember`, `/forget`, और 👎 देने पर वह memory में जाता है ([participant.ts:110](src/participant.ts:110))।
- **RAG (`codexarix_searchCode`)** और हर chat mode के लिए अलग participant भी बने हुए हैं।

यानी graded examples जमा करने की जगह पहले से तैयार है। बस इस record में `grade`, `reasons` और `correctedAnswer` जोड़ने होंगे।

## ज़रूरी मुद्दे

**1. Privacy:** Codexarix का वादा है कि code PC से बाहर नहीं जाता और कोई telemetry नहीं है। Claude से जाँच करवाने का मतलब है prompt, code और Ollama का जवाब Anthropic के server पर भेजना। इसलिए मेरा सुझाव है:
- grading **opt-in हो और default में बंद रहे**, और चालू करते समय साफ़ notice दिखे;
- या grading सिर्फ़ आपके अपने code पर, या synthetic और open-source tasks पर हो, users के data पर नहीं।

**2. Anthropic की शर्तें (Terms):** Anthropic की शर्तें Claude के outputs से competing AI model बनाने या train करने पर रोक लगाती हैं। Claude के grades या सुधारे गए जवाबों पर local model को fine-tune करना इसके दायरे में आ सकता है। Training वाला हिस्सा बनाने से पहले मौजूदा Terms ख़ुद पढ़ लें। यह legal advice नहीं है। Prompt और memory वाला तरीका (point 5) इस जोखिम से काफ़ी हद तक बचता है।

**3. Ollama ख़ुद train नहीं करता, सिर्फ़ model चलाता है।** "लगातार सीखते रहना" असल में इस तरह होगा:
1. graded examples जमा करें
2. बीच-बीच में offline LoRA fine-tune करें (Unsloth या Axolotl से, GPU पर)
3. GGUF या adapter export करें
4. Modelfile में `ADAPTER` लिखकर एक नए tag से Ollama में load करें, जैसे `codexarix-coder:v2`
5. पुराने model से तुलना करें, और नया तभी लगाएँ जब वह बेहतर निकले। Base model fallback के लिए रखा रहे।

शुरुआत `qwen2.5-coder:1.5b` या 7B तक के model से करें, `qwen3-coder:30b` से नहीं। 30B को fine-tune करने में बहुत VRAM लगेगा।

**4. पहले evaluation set बनाएँ।** एक तय local eval set (मान लीजिए 50–200 tasks) और एक scoring script चाहिए, ताकि हर नया model लगाने से पहले नापा जा सके। इसके बिना "सीखने" में model चुपचाप और ख़राब भी हो सकता है और पता नहीं चलेगा।

**5. Weight training से पहले सस्ते तरीके आज़माएँ:**
- Claude के सुधारे हुए जवाबों को memory, RAG या few-shot examples के रूप में prompt में डालें। इसका फ़ायदा तुरंत मिलता है और GPU नहीं चाहिए।
- मुफ़्त local signals को भी grade मानें: tests pass हुए या नहीं, type-check, lint, और user ने edit रखा या undo कर दिया। ये Claude के grade के साथ गिने जाएँ और इनमें privacy की कोई दिक्कत नहीं है।

**6. Data का format:** हर record में `prompt`, `answer`, `grade` (0–10), `reasons`, `correctedAnswer`, `source` (claude/tests/user) और `model` हों। इससे बाद में SFT (सुधरे हुए जवाबों पर) और DPO (अच्छे/बुरे जोड़ों पर) दोनों हो सकेंगे। साथ में ये भी चाहिए:
- duplicate हटाना (dedup)
- भेजने से पहले secrets/API keys साफ़ करना (scrubbing)
- रोज़ की API cost या request की एक सीमा

## Phases, जो मैं सुझाता हूँ
- **(a)** Opt-in Claude grader + local signals → `graded.jsonl` dataset, और अच्छे सुधार memory/few-shot में जाएँ
- **(b)** Eval set + scoring script (Ollama के किसी भी model tag पर चलेगी)
- **(c)** Offline fine-tune → GGUF/adapter → Ollama import script, जिसमें A/B तुलना हो। यह phase Terms जाँचने के बाद ही बनाएँ।

## आपसे जानना है
1. आपके GPU का model और VRAM कितना है?
2. Privacy के लिए कौन-सा तरीका चुनें: opt-in setting (default बंद), या grading सिर्फ़ developer/synthetic tasks पर?
3. Claude तक पहुँच कैसे हो: आपकी Anthropic API key से (extension के अंदर, SecretStorage में), या grading एक अलग script से हो जो आप ख़ुद चलाएँ?
4. महीने का API budget कितना रखें?

जब तक आप design नहीं चुनते, मैं कोई code नहीं बदलूँगा।

### USER 2026-12-05T04:37
नहीं, तुम गलत समझ रहे हो। जो स्टूडेंट्स है वो ओलामा है और टीचर है वो क्लॉड है।

### CLAUDE 2026-12-05T04:37
हाँ, आप सही कह रहे हैं, और मेरा मतलब भी यही था। शायद मेरी लिखावट से उल्टा समझ आया, उसके लिए माफ़ी।

- **Teacher = Claude:** Ollama के जवाब जाँचेगा, नंबर देगा, बताएगा कि क्या ग़लत है, और सही जवाब लिखकर देगा।
- **Student = Ollama (local model):** इन जाँचे हुए उदाहरणों से सीखेगा। पहले memory और few-shot examples के ज़रिए, फिर बाद में fine-tune से।

मैंने पहले जो design और phases (a, b, c) बताए थे, वे इसी हिसाब से हैं। आगे बढ़ने के लिए ये चार बातें बता दीजिए:

1. आपके पास कौन-सा GPU है और उसमें कितना VRAM है?
2. Privacy के लिए क्या रखें: grading एक setting से चालू हो जो default में बंद रहे, या grading सिर्फ़ आपके अपने या synthetic tasks पर हो?
3. Claude तक पहुँच कैसे हो: आपकी Anthropic API key extension के अंदर रहे, या grading एक अलग script करे जिसे आप ख़ुद चलाएँ?
4. महीने का API budget कितना रखें?

### USER 2026-12-05T04:43
मेरी सिस्टम कई सारी चीज़ें तुम्हें पता है। टीचर के लिए क्लॉड कोड CMD वाला यूज़ कर लो, और वहाँ पे मैंने लॉगिन करके रखा हुआ है, तो तुम वो चीज़ कर पाओगे। और अगर नहीं हो रही है तो बता देना, तो फिर और उसके अलावा तुम्हारे पास कुछ सजेशंस है तो वो भी बता देना।

### CLAUDE 2026-12-05T04:44
हाँ, Claude Code CLI से teacher का काम हो जाता है। मैंने आपके PC पर एक test चलाकर देखा।

## Test
Student के जवाब में यह code था: `function sum(a){ let s; for (const x of a) s += x; return s; }`

Teacher (`claude -p`, Haiku model) ने ~3 सेकंड में JSON में grade दिया:
- **grade: 3/10**
- गलती पकड़ी: `s` को शुरू में कोई value नहीं दी गई, इसलिए function `NaN` लौटाता है, और खाली array पर `0` की जगह `undefined` आता है।
- सही जवाब भी दिया: `let total = 0; ...`

तीन बातें ध्यान रखनी होंगी:
- **Prompt stdin से भेजना होगा।** Command-line argument में देने पर PowerShell 5.1 उसके quotes बिगाड़ देता है। पहली कोशिश इसी वजह से गड़बड़ हुई।
- **`--tools ""` लगाना ज़रूरी है।** इसके बिना Claude tools चलाने की कोशिश करता है।
- **Command एक खाली folder से चलानी है।** Repo के अंदर चलाने पर पूरा CLAUDE.md हर बार साथ में load होता है और कई गुना ज़्यादा tokens लगते हैं।

## आपके system के बारे में ज़रूरी बात
- **GPU:** PC में NVIDIA GPU नहीं है, सिर्फ़ Intel UHD 770 है। RAM 32 GB है। इसका मतलब Ollama CPU पर चल रहा है, और इस PC पर fine-tuning (LoRA) व्यावहारिक नहीं है। 0.5B जैसा बहुत छोटा model घंटों में शायद बन जाए, पर 7B का नहीं बनेगा।
- **पुराने custom models:** आपके पास `english-tutor-v2`, `trading-research-v4`, `ceh-tutor` जैसे models पहले से हैं। इन्हें कैसे बनाया था? Colab पर, किसी किराए के GPU पर, या सिर्फ़ Modelfile (system prompt) से?

## मेरे सुझाव
1. **"सीखना" पहले prompt के ज़रिए हो, weights बदलकर नहीं।** Teacher जो सुधार देगा वह एक local "lessons" store में जाएगा। अगली बार मिलता-जुलता सवाल आने पर वह lesson few-shot example की तरह student के prompt में जोड़ा जाएगा। मिलते-जुलते सवाल पहले से मौजूद `nomic-embed-text` embeddings से ढूँढे जाएँगे। यह CPU पर तुरंत काम करेगा और GPU नहीं चाहिए।
2. **Feature opt-in रहेगा।** Setting `codexarix.ai.teacher.enabled` default में `false` रहेगी। चालू होने पर 👎 देने से, या "Ask Teacher" command से, उस जवाब को grade करवाया जाएगा। Data Anthropic के पास जाएगा, इसलिए चालू करते समय एक notice दिखेगा। Prompt भेजने से पहले उसमें से secrets हटाए जाएँगे, और रोज़ की grading की एक सीमा होगी।
3. **यह सिर्फ़ आपके इस्तेमाल के लिए है।** यह आपके Claude login और subscription की limits से चलेगा। Codexarix के दूसरे users के पास आपका login नहीं होगा, इसलिए उनके लिए यह feature बंद रहेगा।
4. **Eval script बनाएँ।** Script एक तय सवालों के set को Ollama के किसी model (`coder-32k`, `qwen3-coder:30b`, आगे चलकर fine-tuned model) से हल करवाएगी, teacher उनकी grading करेगा, और score की तुलना मिलेगी। इससे पता चलेगा कि lessons से student सच में सुधर रहा है या नहीं।
5. **मुफ़्त local signals भी grade गिने जाएँ:** tests, type-check, और user ने edit रखा या undo किया।
6. **Fine-tuning बाद में होगी, किसी बाहरी GPU (जैसे Colab) पर।** पर उससे पहले Anthropic की Terms ज़रूर देख लें, क्योंकि उनकी शर्तें Claude के outputs पर दूसरे AI models को train करने पर रोक लगा सकती हैं। Lessons और few-shot वाला तरीका इस जोखिम से काफ़ी हद तक बचता है।

**Phase 1:** teacher grading → `graded.jsonl` → lessons store → उन lessons को student के prompt में जोड़ना, साथ में tests।

**Phase 2:** eval set और scoring script।

### USER 2026-12-05T04:47
हाँ, शुरू करो

### CLAUDE 2026-12-05T05:23
Now extension.ts and package.json.

### CLAUDE 2026-12-05T05:33
Phase 1 तैयार है और commit हो गया है: `6a48551ec45`, branch `claude/teacher-student-db6d12` पर। अब Claude teacher बनकर Ollama (student) के जवाब जाँचता है, और उसके बताए lessons अगले जवाबों के prompt में डाले जाते हैं। Editor के अंदर का UI flow अभी नहीं चलाकर देखा है।

## कैसे काम करता है
1. **चालू करना:** Settings में `codexarix.ai.teacher.enabled` चालू करें। यह default में बंद रहता है। पहली बार इस्तेमाल पर एक चेतावनी दिखती है कि question और answer Anthropic को भेजे जाएँगे, और आपकी मंज़ूरी के बाद ही आगे बढ़ता है।
2. **Grade करवाना:**
   - chat में **`/grade`** लिखें। पिछले जवाब का grade, कारण, सही जवाब और lesson उसी chat में दिखेंगे।
   - या किसी जवाब पर **👎** दें। Grading पीछे चलती है और नतीजा एक notification में आता है। "क्या ग़लत था" वाला memory box पहले की तरह ही खुलता है।
3. **Teacher कैसे चलता है:** extension `claude -p --output-format json --tools ""` चलाता है। Prompt stdin से जाता है, और command एक खाली folder में चलती है ताकि project का CLAUDE.md load न हो। आपका मौजूदा login ही इस्तेमाल होता है।
4. **जो data PC पर बचता है**, वह Codexarix AI के storage में रहता है:
   - `graded.jsonl` में हर जवाब की एक line: prompt, answer, grade, reasons, correctedAnswer, lesson। यह बाद में fine-tuning (SFT/DPO) के काम आएगा।
   - `lessons.md` में teacher के rules, सिर्फ़ उन जवाबों से जिनका grade 7 या उससे कम था। इस file को आप ख़ुद edit कर सकते हैं।
5. **Student कैसे सीखता है:** हर नए सवाल पर उससे जुड़े lessons (8 तक) Ask और Agent दोनों के system prompt में जोड़े जाते हैं। इसके लिए GPU नहीं चाहिए।
6. **सुरक्षा:**
   - भेजने से पहले keys, tokens और passwords हटा दिए जाते हैं।
   - रोज़ की सीमा है, default 50।
   - Teacher वाली settings machine scope में हैं, इसलिए कोई project अपनी settings से इन्हें बदल नहीं सकता।

Commands: **Open Teacher Lessons** और **Open Graded Answers**।

## जाँच
- **Unit tests:** 35/35 pass, जिनमें नए 8 tests हैं ([teacher.test.ts](extensions/codexarix-ai/src/test/teacher.test.ts))। पूरे extension का type-check साफ़ है।
- **असली `claude` CLI के साथ:** extension जैसा ही `spawn` करके चलाया। Teacher ने ग़लत `sum` function को **4/10** दिया, bug पकड़ा, सही code दिया, और यह lesson दिया: "Initialize accumulators explicitly…"। Code में रखी गई key भेजने से पहले `[REDACTED]` हो गई थी।
- **जो अभी नहीं हुआ:**
  - editor के अंदर `/grade`, 👎 और consent dialog नहीं चलाकर देखे;
  - ESLint नहीं चला;
  - अभी सिर्फ़ Ask वाले जवाब grade होते हैं, agent वाले नहीं।
- **Install:** यह बदलाव installed app में तभी आएगा जब branch main में merge होगी और नया release build बनेगा।

## मुख्य files
- [teacher.ts](extensions/codexarix-ai/src/teacher.ts): prompt, parsing, secrets हटाना, lessons चुनना
- [teacherService.ts](extensions/codexarix-ai/src/teacherService.ts): CLI चलाना, consent, files
- [participant.ts](extensions/codexarix-ai/src/participant.ts): `/grade`, 👎, और lessons को prompt में जोड़ना

अगला phase (Phase 2) eval set और scoring script का है, जिससे नापा जा सके कि lessons से student सच में सुधर रहा है या नहीं।

### USER 2026-12-05T05:46
पहले चेक कर लो कि सारी चीज़ें अच्छे से चल रही है कि नहीं, उसके बाद फेज़ 2 शुरू करना। और

### CLAUDE 2026-12-05T05:48
Fix हो गया और compile भी हो गया। अब app दोबारा खोलकर Agent mode में असली flow जाँच रहा हूँ।

### CLAUDE 2026-12-05T05:55
Consent dialog ठीक दिख रहा है। अब "Send to Claude" दबाकर grade आने का इंतज़ार कर रहा हूँ।

### CLAUDE 2026-12-05T06:00
Fix compile हो गए, tests 35/35 pass हैं। App दोबारा खोलकर 👎 वाला flow एक बार और जाँच रहा हूँ।

### CLAUDE 2026-12-05T06:09
App में जाँच पूरी हो गई। Teacher अब ठीक से काम कर रहा है, पर जाँच के दौरान दो कमियाँ मिलीं, जिन्हें मैंने ठीक कर दिया है।

## कैसे जाँचा
Codexarix Code की एक अलग, throwaway window खोली, जिसमें इस branch वाला extension load था। Student model `coder-32k` था और teacher Claude Haiku।

| जाँच | नतीजा |
|---|---|
| Agent mode में student का जवाब | ✅ (10 से 58 सेकंड, CPU पर) |
| `/grade` पहली बार चलाने पर consent dialog ("Send to Claude") | ✅ |
| `/grade` से chat में grade, कारण, सुधरा हुआ code, नया lesson और "Open Lessons" button | ✅ |
| 👎 देने पर पीछे grading, और साथ में "What Was Wrong?" box | ✅ |
| `graded.jsonl` में पूरा record (prompt, answer, grade, reasons, corrected answer, lesson) | ✅ |
| Grade 6 और 7 वाले जवाबों पर lesson जुड़ा, 9/10 वाले पर नहीं | ✅ |
| Lessons अगले सवाल के prompt में पहुँचते हैं | ✅ (lessons चुनने वाले code से अलग से जाँचा) |

## मिली और ठीक की गई कमियाँ (commit `3ff96709606`)
1. **बड़ी कमी:** इस build के mode picker में सिर्फ़ **Agent** mode दिखता है, Ask mode छिपा है। इसलिए `/grade` कहीं से चलाया ही नहीं जा सकता था, और agent के जवाबों में grade करने लायक कुछ नहीं था। अब `/grade` Agent mode में भी है, और agent का आख़िरी जवाब, उसके tool calls के साथ, grade होता है।
2. 👎 के बाद "Claude is grading…" वाली progress तब तक खुली रहती थी जब तक आप grade वाला notification बंद न करें। अब grade आते ही वह बंद हो जाती है।
3. छोटी बात: lessons file में header के बाद एक ख़ाली line जोड़ दी।

Tests 35/35 pass हैं, और extension का type-check साफ़ है।

## एक बात ध्यान देने की
Small model ने lesson मिलने के बाद भी उसे हमेशा नहीं माना। Median वाले सवाल में उसने फिर से input array बदल दिया। Phase 2 का eval set इसी तरह की चीज़ नापेगा: lessons से असल में कितना सुधार होता है।

ESLint अभी नहीं चलाया है, और ये changes installed app में तभी आएँगे जब branch main में merge होगी और नया build बनेगा।

### USER 2026-12-05T08:26
Phase 2 शुरू करो

### CLAUDE 2026-12-05T08:27
Now replace the service's private `runCli` with the shared runner.

### CLAUDE 2026-12-05T08:27
Now the pure evaluation module.

### CLAUDE 2026-12-05T08:28
Now the task set (20 JavaScript tasks with hidden edge-case tests).

### CLAUDE 2026-12-05T08:30
While the 1.5B run goes, a short README for the eval folder:

### CLAUDE 2026-12-05T08:30
Task set, CLI और README तैयार हैं। `qwen2.5-coder:1.5b` पर पूरा eval (lessons के बिना और lessons के साथ) पीछे चल रहा है; पूरा होते ही नतीजे देखूँगा।

### CLAUDE 2026-12-05T08:32
Phase 2 का code `996011864d7` में commit हो गया है। अब 7B model (`coder-32k`) का पूरा eval पीछे चल रहा है, lessons के बिना और lessons के साथ। CPU पर इसमें लगभग 15–30 मिनट लगेंगे; पूरा होते ही नतीजे के साथ report दूँगा।

### CLAUDE 2026-12-05T08:38
Phase 2 पूरा हो गया और commit `996011864d7` में है। अब किसी भी Ollama model को नापा जा सकता है, और यह भी देखा जा सकता है कि teacher के lessons से वह सच में सुधरता है या नहीं।

## क्या बना
- **`eval/tasks.json`:** JavaScript के 20 tasks, जैसे sum, median, debounce, LRU cache, `escapeHtml` और SQL query। हर task के tests वे चीज़ें भी जाँचते हैं जो एक अच्छा जवाब बिना कहे करता है: input array न बदलना, खाली input को संभालना, escaping, और parameterized SQL। हर task के लिए एक reference हल लिखकर पक्का किया कि सारे tests सही हैं।
- **`npm run eval -- --model <नाम>`:**
  - model से हर सवाल temperature 0 पर पूछता है, ताकि अलग-अलग runs की तुलना हो सके;
  - जवाब के code पर tests एक बंद sandbox में चलाता है, जहाँ files लिखना और दूसरे programs चलाना मना है, और समय की एक सीमा है;
  - आख़िर में एक table छापता है।
- **`--lessons`:** हर model को दो बार चलाता है, lessons के बिना और lessons के साथ।
- **`--teacher`:** Claude हर जवाब को grade भी करता है। इसे haiku के साथ 2 tasks पर चलाकर जाँचा: grades 9 और 6 आए।
- इस्तेमाल का तरीका [eval/README.md](extensions/codexarix-ai/eval/README.md) में लिखा है। Tests 41/41 pass हैं।

## असली नतीजे (आपके PC पर, CPU)

| Model | Lessons | पास हुए tasks | पास हुए tests | समय प्रति task |
|---|---|---|---|---|
| qwen2.5-coder:1.5b | नहीं | 11/20 | 61/75 | 2.2 s |
| qwen2.5-coder:1.5b | हाँ | **9/20** ⬇ | 61/75 | 2.4 s |
| coder-32k (7B) | नहीं | 13/20 | 66/75 | 7.6 s |
| coder-32k (7B) | हाँ | **15/20** ⬆ | 69/75 | 8.3 s |

**इनका मतलब:**
- **7B पर lessons काम आए।** `median` में अब input array नहीं बदलता, और `average` खाली array को सही से संभालता है। ये वही दो बातें हैं जो teacher ने पहले सिखाई थीं।
- **1.5B पर lessons नुकसानदेह रहे।** उसने "खाली input पर error दो" वाला lesson `sum` पर भी लगा दिया, जहाँ खाली array का सही जवाब 0 है। यानी lesson ज़रूरत से ज़्यादा फैल गया। Eval ने यह पकड़ लिया, और इसी के लिए वह बना था।
- **एक सावधानी:** ये दोनों lessons median और average जैसे सवालों से ही बने थे। इसलिए 7B का +2 थोड़ा ज़्यादा अच्छा दिखता है। सही तस्वीर तब मिलेगी जब lessons आपके असली इस्तेमाल से आएँगे।

## Phase 1 में भी एक बदलाव
Claude CLI चलाने वाला code अब साझा module [claudeCli.ts](extensions/codexarix-ai/src/claudeCli.ts) में है, जिसे extension और eval दोनों इस्तेमाल करते हैं। Type-check साफ़ है, और eval में `--teacher` से यह code चलकर ठीक निकला। पर बदलाव के बाद app के अंदर `/grade` दोबारा नहीं चलाया है।

## आगे के दो रास्ते
1. **Lessons को सुधारना:** lesson को सिर्फ़ मिलते-जुलते सवालों पर लगाना, और हर नए lesson को eval से जाँचकर ही रखना। इससे 1.5B वाली गिरावट रुकेगी।
2. **Phase 3 (fine-tuning):** इसके लिए GPU चाहिए, जो इस PC में नहीं है (जैसे Colab), और पहले Anthropic की Terms भी देखनी होंगी।

### USER 2026-12-05T10:04
Lessons सुधारो

### CLAUDE 2026-12-05T10:10
Evaluation file is fine. Replace the old selection test with tests for the new functions.

### CLAUDE 2026-12-05T10:11
Eval चलने तक README में नए options (`--graded`, `--similarity`) जोड़ रहा हूँ।

### CLAUDE 2026-12-05T10:11
README अपडेट हो गया। Eval अभी पीछे चल रहा है (दोनों models, lessons के बिना और साथ); पूरा होते ही नतीजे देखकर commit और report करूँगा।

### CLAUDE 2026-12-05T10:19
Lessons में सुधार हो गया और commit `bff42f14e04` में है। अब lessons 1.5B model को नुकसान नहीं पहुँचाते, और 7B को पहले जैसा ही फ़ायदा देते हैं।

## समस्या क्या थी
Teacher का एक lesson ("खाली array पर error दो") हर सवाल के साथ भेजा जा रहा था। छोटे model ने उसे `sum` पर भी लगा दिया, जहाँ सही जवाब 0 है। मैंने जाँचकर देखा: lesson के अपने text से तुलना करने पर हर सवाल लगभग बराबर मिलता-जुलता दिखता है, इसलिए उससे यह तय नहीं हो सकता कि lesson कहाँ लगाना है।

## क्या बदला
1. **Teacher अब lesson में यह भी लिखता है कि वह कहाँ लागू नहीं होता।** नया lesson कुछ ऐसा है: "mean, min और max के लिए खाली input पर error दो। Sum (0) या count (0) पर यह लागू नहीं होता।"
2. **Teacher का lesson सिर्फ़ मिलते-जुलते सवालों पर दिया जाता है।** नए सवाल की तुलना उस सवाल से होती है जिससे lesson बना था (embedding model `nomic-embed-text` से, threshold 0.8)। यह threshold नई setting `codexarix.ai.teacher.lessons.similarity` से बदला जा सकता है।
3. **जो lessons आप `lessons.md` में ख़ुद लिखते हैं, वे हर सवाल पर लगते हैं।** अगर embedding model न चले, तो teacher का कोई lesson नहीं भेजा जाता। यह सुरक्षित default है।
4. **Eval में "Lesson effects" table:** हर lesson के लिए दिखाती है कि उसने किन tasks पर मदद की और किन पर नुकसान किया।

## नतीजे (नए lessons के साथ)

| Model | Lessons के बिना | Lessons के साथ | पहले (पुराने तरीके से) |
|---|---|---|---|
| qwen2.5-coder:1.5b | 11/20 | **11/20** | 9/20 ⬇ |
| coder-32k (7B) | 13/20 | **15/20** ⬆ | 15/20 |

- 7B पर दोनों lessons ने `median` और `average` ठीक किए, और `sum` नहीं बिगड़ा।
- 1.5B पर lessons से अब न फ़ायदा हुआ, न नुकसान।

## दो ईमानदार बातें
- **`sum` तक lessons अब भी पहुँचे।** Eval के सारे सवाल एक ही ढाँचे में लिखे हैं, इसलिए `sum` का सवाल threshold पार कर गया। वहाँ नुकसान इसलिए नहीं हुआ क्योंकि नए lesson में "sum पर लागू नहीं" साफ़ लिखा है, similarity की वजह से नहीं।
- **Ollama CPU पर temperature 0 और fixed seed के बावजूद पूरी तरह एक जैसे जवाब नहीं देता।** `parse-query` का नतीजा बिना किसी lesson के 2 से 1 test पर बदल गया। इसलिए ±1 test का फ़र्क़ noise मानें।

Tests 44/44 pass हैं। इस बदलाव के बाद app के अंदर lessons चुनने वाला हिस्सा नहीं चलाकर देखा, पर वही code eval में असली Ollama embeddings के साथ चला है। ESLint नहीं चला। Phase 1 से अब तक का सारा काम अभी इसी branch पर है और installed app में तभी आएगा जब यह main में merge होगी और नया build बनेगा।

### USER 2026-12-05T10:19
हाँ, merge करो

### CLAUDE 2026-12-05T10:20
Merge हो गया। Local `main` अब `bff42f14e04` पर है।

- Main पर कोई नया commit नहीं था, इसलिए merge सीधा fast-forward हुआ और कोई conflict नहीं आया। Main `R:/PersonalProject/codexarix-main` में checked out है; वह folder पहले से साफ़ था और अब अपडेट हो गया है।
- Main में ये 4 commits आए:
  1. `6a48551ec45`: teacher (Claude), `/grade`, 👎 पर grading, lessons
  2. `3ff96709606`: Agent mode में teacher, और progress वाली bug का fix
  3. `996011864d7`: eval set और `npm run eval`
  4. `bff42f14e04`: lessons सिर्फ़ मिलते-जुलते सवालों पर, और साथ में यह कि वे कहाँ लागू नहीं होते
- Main पर अब ठीक वही code है जिस पर tests 44/44 pass हुए थे, इसलिए tests दोबारा नहीं चलाए।

अभी GitHub (`origin/main`) पर push नहीं किया है; local main उससे 4 commits आगे है। ये बदलाव installed app में तब आएँगे जब नया release build बनेगा।
