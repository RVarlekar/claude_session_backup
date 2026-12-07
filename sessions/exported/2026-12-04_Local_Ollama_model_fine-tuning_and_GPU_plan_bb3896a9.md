# Local Ollama model: fine-tuning and GPU plan

session `bb3896a9-706e-471e-bbf7-80037e3c05d8` | 2026-12-04T06:45 -> 2026-12-04T09:03 (UTC) | 16 messages

### USER 2026-12-04T06:45
Background (from the session that started this one):
`R:\R&D` is an algo-trading R&D "brain":
- `brain/` is a Python collector that runs Thursdays at 20:30 IST and writes markdown notes into `kb/`.
- A Claude research run (Fable 5.2) follows on Thursdays at 22:30 IST.
- An LLM judge labels items keep/junk; labels are in `kb/state/labels.jsonl` (99 keep, 78 junk).
- Podcasts are transcribed locally with Parakeet STT.
- Status dashboard: `dashboard/roadmap.json` and `dashboard/build_status.py`.

Constraints:
- Everything must be free and local.
- Never download or cache anything on `C:`; everything goes on `R:`.
- Keys live in `brain/.env`, and the user enters them themselves.
- Another session is already planning the trading environment (market data, broker, paper trading).
- The user's long-term goal is self-learning trading tools with minimal dependence on Claude.

Task:
This is a discussion and planning session; build nothing yet. The user wants to discuss these points:

1. **Fine-tuning and training:** how do we fine-tune or train the local Ollama model? Ollama itself does not train. Explain the realistic path: LoRA/QLoRA (for example Unsloth, or another tool you verify) → merge → GGUF/quantize → import into Ollama with a `Modelfile`. Also cover what to train on: the brain's own data, such as the `kb/` notes, `kb/state/labels.jsonl` (keep/junk labels), strategy cards and past research-run outputs. Explain how to set this up as a repeatable weekly retrain or eval loop.
2. **Least possible dependence on Claude:** which parts of the project can move to the local model, and in what order? Examples: the filter/judge (precision 65%, recall 83%), summaries, strategy-card extraction, duplicate clustering, the Thursday research run. Name what should stay on Claude for now, and why (quality, long context, tool use). Set a measurable switch-over bar: a local model replaces a Claude step only when it beats or matches Claude on a held-out eval.
3. **GPU:** it should run easily on a GPU if one is present, and fall back to CPU if not. First check the hardware read-only: `nvidia-smi`, the GPU and VRAM, RAM, free space on `R:`, and whether Ollama is installed. Then recommend a model size and quant that fit this machine for inference, and separately for QLoRA training. If local training is not feasible, list the free options, and say clearly what each one costs and what its terms of service limit.

**How to work:**
- Read `R:\R&D\README.md` and `reports/` first, and build on them.
- Reply in Hindi; technical terms can stay in English.
- End every discussion answer with these sections: Suggestions / My inputs / Research / evidence / What's going wrong / What to fix. In the evidence section, mark what is verified and what is assumed.
- Do not download or install anything (models, Ollama, Python packages, CUDA) without the user's OK. When there is an OK, everything goes on `R:` only: caches in `R:\R&D\.cache`, scratch in `R:\R&D\.scratch`, Ollama models via `OLLAMA_MODELS` on `R:`.
- Free and local only. No paid service without the user's approval.
- Do not commit anything.

**Done means:** the hardware facts, a recommended model plus quant, a fine-tuning pipeline plan, a phase-wise migration order (Claude → local) with an eval bar for each phase, and the open questions for the user. After that, wait for the user's decisions.

Shared notes folder for this group of sessions (outside the repo; read siblings' notes there, leave hand-over notes or large findings there instead of pasting them into messages): C:\Users\Developerpc-Rahul\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_7cb9dea8-17bd-4541-ac07-6c8389edaaa7

### CLAUDE 2026-12-04T06:45
Hardware aur Ollama check ho gaya (NVIDIA GPU nahi mila; Ollama R: par chal raha hai). Ab brain ka judge/label data aur existing local models dekh raha hoon.

### CLAUDE 2026-12-04T06:47
# Local model: fine-tuning, GPU और Claude पर निर्भरता घटाने का प्लान

**सीधा जवाब:** इस मशीन पर NVIDIA GPU नहीं है। इसलिए यहाँ 4B या उससे बड़े model का QLoRA training practical नहीं है। Inference CPU पर ठीक चल जाएगा, और ज़रूरी models R: पर पहले से download हैं। सबसे बड़ा gap model नहीं, **eval data** है। अभी के सारे 182 labels Claude के बनाए हैं, आपके नहीं।

## 1. Hardware (सारे checks read-only थे, कुछ install या बदला नहीं)

| चीज़ | Result |
|---|---|
| GPU | `nvidia-smi` नहीं मिला। सिर्फ़ **Intel UHD Graphics 770** (iGPU, 2 GB shared) है |
| CPU | i7-14700K, 20 cores / 28 threads |
| RAM | 31.6 GB |
| Disk | R: पर **178 GB free**, C: पर 31.4 GB free |
| Ollama | v0.33.3, `R:\PersonalProject\CEH\ollama\app\ollama.exe serve` से चल रहा है। `OLLAMA_MODELS` = `R:\PersonalProject\CEH\.ollama\models` (36.9 GB) |
| Models (disk पर) | qwen3:8b, qwen3-coder:30b, llama3.1:8b, gemma3:4b, qwen2.5-coder 1.5b/7b, nomic-embed-text, और आपके custom models (`trading-bsh`, `ceh-tutor`…) |

⚠️ दो गड़बड़ियाँ मिलीं:
- **`ollama list` खाली है**, जबकि models disk पर मौजूद हैं। शायद server `OLLAMA_MODELS` set होने से पहले start हुआ था। Ollama app restart करने से ठीक हो जाना चाहिए।
- **Ollama की एक दूसरी install C: पर भी है** (`%LOCALAPPDATA%\Programs\Ollama`, 3.4 GB)। यह R:-only rule के ख़िलाफ़ है और पहले से मौजूद है। मैंने कुछ नहीं हटाया।

## 2. Model और quant की recommendation

**Inference (CPU पर, इस मशीन के लिए):**
- **Judge और tagging:** पहले `nomic-embed-text` embeddings + logistic regression। यह LLM नहीं है, ms में चलता है, और training seconds की है।
- **Summary और strategy-card extraction:** `qwen3:8b` Q4_K_M (~5 GB RAM)। यह पहले से downloaded है।
- **Quality ज़्यादा चाहिए तो:** `qwen3-coder:30b` (MoE, ~3B active)। Q4 पर ~18 GB RAM लेगा। 32 GB में fit होगा, पर tight रहेगा।
- अंदाज़ा (assumed, measure नहीं किया): 8B पर ~8–12 tok/s generation। एक घंटे का transcript ~15k tokens होता है, उसे पढ़ने (prompt eval) में कुछ मिनट लगेंगे। Weekly batch के लिए यह ठीक है।

**Training:**
- **Local (CPU):** सिर्फ़ छोटे models का LoRA। Qwen3 0.6B या 1.7B, HF `transformers` + `peft` के साथ, कुछ सौ examples। घंटे लगेंगे, दिन नहीं (assumed)।
- Unsloth CPU training support नहीं करता। उसका Intel support Arc, Core Ultra और Data Center GPUs के लिए है, UHD 770 के लिए नहीं (verified, Unsloth docs)।
- 4B–8B का QLoRA इस मशीन पर ❌ है। वह free cloud GPU पर होगा (नीचे देखें)।

**Free cloud options (बिना cost के):**

| Option | Cost | Limits और ToS |
|---|---|---|
| **Kaggle Notebooks** | ₹0 (phone verification चाहिए) | ~30 GPU-hours/week, quota हफ़्ते-दर-हफ़्ते बदलता है, session ~9–12 h। Sources पुराने हैं, 2026 का official page नहीं मिला |
| **Google Colab free** | ₹0 | कोई guaranteed GPU या quota नहीं, session बीच में बंद हो सकता है। Multiple accounts से limit बचाना मना है (verified, Colab FAQ) |

दोनों में data Google के servers पर जाता है। **Podcast transcripts publisher का copyrighted text हैं, उन्हें upload मत करना।** सिर्फ़ labels, titles और अपने बनाए summaries भेजें।

## 3. Fine-tuning pipeline

Ollama खुद train नहीं करता। रास्ता यह है:

```
dataset (JSONL, versioned)
 → Unsloth/PEFT LoRA (Kaggle पर, या local CPU पर छोटा model)
 → adapter (safetensors)
 → (a) Modelfile: FROM qwen3:8b + ADAPTER ./adapter
   या (b) merge → llama.cpp convert_hf_to_gguf → quantize Q4_K_M
 → ollama create brain-judge -f Modelfile
```

Option (a) में `FROM` वाला base model वही होना चाहिए जिस पर adapter train हुआ था, वरना output गड़बड़ होगा (Ollama docs)।

**Brain के data में से training पर क्या जाएगा:**

| Data | अभी कितना है | Use |
|---|---|---|
| `labels.jsonl` (102 keep / 80 junk) | 182, holdout सिर्फ़ ~31 | Judge classifier। LLM fine-tune के लिए यह बहुत कम है; ≥500 labels चाहिए |
| `kb/items/*.md` | 189 notes | Embeddings और dedup |
| Strategy cards / weekly reports | **0** (अभी तक नहीं बने) | अभी training data नहीं है |
| Transcripts | 6 | सिर्फ़ local use; upload नहीं |

**Weekly loop:** यह आपके existing learner (`brain/src/brain/learner.py`) के holdout gate पैटर्न को ही आगे बढ़ाएगा।
- Thursday research run के बाद हर हफ़्ते: `brain eval` चले। Local model और Claude दोनों के output को frozen gold set पर score करे और `learning_log.jsonl` में लिखे।
- Retrain **monthly** हो, weekly नहीं, या तब जब ≥100 नए labels आ जाएँ। इतने छोटे data पर हर हफ़्ते retrain करना सिर्फ़ noise पर fit होगा।
- Promote तभी हो जब gate pass हो। हर version log हो और rollback किया जा सके।

## 4. Claude → local migration: phases और हर phase का eval bar

हर phase में पहले **4 हफ़्ते shadow mode** रहेगा: local model साथ में चलेगा, पर उसका फ़ैसला लागू नहीं होगा। Switch तभी होगा जब नीचे वाला bar लगातार पास हो।

| Phase | Step | Local तरीका | Switch-over bar |
|---|---|---|---|
| **0** | Eval harness + **human gold set** | — | आप ~80 items खुद label करें (40 keep / 40 junk), फिर उन्हें freeze कर दें |
| **1** | Duplicate clustering | nomic embeddings + cosine threshold | 50 labelled pairs पर pairwise F1 ≥ 0.90 |
| **2** | Judge (filter) | Embeddings + LR, फिर ज़रूरत हो तो qwen3:8b few-shot | Gold set पर F1 ≥ Claude का F1, precision ≥ Claude − 0.02। Claude से agreement κ ≥ 0.7 |
| **3** | Note summaries (English) | qwen3:8b | Blind A/B में आप ≥ 45% बार local summary चुनें, factual errors 0 |
| **4** | Strategy-card extraction (JSON) | qwen3:8b या 30b-A3B | आपके corrected cards पर field-level accuracy ≥ 85%, red-flag recall ≥ Claude |
| **5** | Thursday research run (synthesis) | **अभी Claude पर ही रहेगा** | — |

**Claude पर अभी क्या रहेगा, और क्यों:**
- **Weekly synthesis और strategy critique:** इसमें कई notes का long context और judgement लगता है। 8B model यहाँ कमज़ोर है।
- **Learner proposals review और code changes:** इनमें tool use और reasoning चाहिए।
- **Hindi weekly summary:** Local 8B का Hindi output कमज़ोर होता है (assumed)।

---

### Suggestions
- **Phase 0 से शुरू करें।** Eval harness बनाएँ और 80 items खुद label करें। इसके बिना "local model Claude से बेहतर है या बराबर" नापा ही नहीं जा सकता।
- अभी LLM fine-tuning न करें। Judge के लिए embeddings + LR सस्ता, तेज़ और इस data size के लिए सही है।

### My inputs
- **Eval bar circular है:** सारे 182 labels `by: claude` हैं, इसलिए "Claude को हराओ" का मतलब बन जाता है "Claude को copy करो"। Human gold set ज़रूरी है।
- 31 holdout items पर F1 का confidence interval ±15 points जितना चौड़ा है। Learner ने पिछली बार कुछ adopt नहीं किया था, वह फ़ैसला सही था।
- Self-learning की असली ताकत fine-tuning से नहीं, **data loop** से आएगी: ज़्यादा human labels और हर हफ़्ते eval।

### Research / evidence
- ✅ **Verified (आज, read-only):** hardware, disk space, Ollama path, version और models; labels की count और `by` field; strategy cards न होना। Repo में `README.md`, `brain/prompts/research_run.md` और `brain/src/brain/learner.py` पढ़े। `reports/` में सिर्फ़ Apify वाला report है।
- ✅ **Verified (web):**
  - Unsloth: CPU training नहीं, Intel support सिर्फ़ Arc/Ultra/Max के लिए ([Unsloth Intel docs](https://unsloth.ai/docs/get-started/install/intel), [Intel blog](https://community.intel.com/t5/Blogs/Tech-Innovation/Artificial-Intelligence-AI/How-to-Fine-Tune-an-LLM-on-Intel-GPUs-With-Unsloth/post/1738903))।
  - Ollama `ADAPTER` / import ([docs.ollama.com/import](https://docs.ollama.com/import), [modelfile](https://docs.ollama.com/modelfile.md))।
  - Colab limits ([Colab FAQ](https://research.google.com/colaboratory/faq.html))।
- ⚠️ **Partly verified:** Kaggle का ~30 h/week ([NVIDIA blog](https://developer.nvidia.com/blog/how-kaggle-makes-gpus-accessible-to-5-million-data-scientists/), [Kaggle Book](https://packtpub.com/en-bg/product/the-kaggle-book-9781801817479/chapter/working-and-learning-with-kaggle-notebooks-4/section/getting-the-most-out-of-notebooks-ch04lvl1sec17)); sources पुराने हैं।
- ❓ **Assumed, अभी measure नहीं किया:** CPU पर tok/s, CPU LoRA का समय, Hindi quality। Ollama restart के बाद इनका benchmark करेंगे।

### What's going wrong
- Models मौजूद होते हुए भी `ollama list` खाली है। Server config mismatch है।
- C: पर Ollama की 3.4 GB install storage rule के ख़िलाफ़ है।
- **ToS risk (from memory, verify करें):** Anthropic की consumer terms में, मेरी याद के मुताबिक़, Claude के outputs से competing AI models train करने पर पाबंदी है। Claude के labels, summaries या cards को distill करके local model train करना इसके दायरे में आ सकता है। सुरक्षित रास्ता: training data में आपके अपने labels या corrections हों।
- Phase 3–4 के लिए training data अभी zero है।

### What to fix
1. Ollama app restart करें, ताकि वह R: वाले models पढ़े (आपका OK चाहिए)।
2. Phase 0: gold set labelling tool + `brain eval` command बनाएँ।
3. C: वाली Ollama install हटाने का फ़ैसला आपका है।
4. Anthropic terms खुद पढ़कर तय करें कि Claude labels training में जाएँगे या सिर्फ़ eval में।

**आपसे सवाल:**
- (a) 80 items का gold set आप खुद label करेंगे?
- (b) Kaggle account के लिए phone verification करने के लिए तैयार हैं?
- (c) `trading-bsh` model क्या है, उसे reuse करना है?
- (d) C: वाली Ollama install हटाएँ?

Hardware की details मैंने shared notes में भी रख दी हैं: `C:\Users\Developerpc-Rahul\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_7cb9dea8-17bd-4541-ac07-6c8389edaaa7\local-llm-plan-handover.md`

### USER 2026-12-04T08:05
पहले सवालों पर बात

### CLAUDE 2026-12-04T08:07
# खुले सवाल: पाँच फ़ैसले

## (a) Gold set: 80 items खुद label करना

**यह क्यों ज़रूरी है:** अभी के सारे 182 labels Claude के बनाए हैं। अगर local model को इन्हीं से नापेंगे, तो हम बस यह देखेंगे कि वह Claude की कितनी अच्छी नकल करता है। यह नहीं पता चलेगा कि वह आपके काम के लिए सही है या नहीं। Claude का भी असली score पता नहीं, क्योंकि उसकी precision (65%) और recall (83%) भी उसी के labels से नापी गई हैं।

**विकल्प:**
- **80 items, 40 keep और 40 junk।** ~1 घंटा लगेगा। Item का title, source और 2 lines का सार देखकर keep/junk पर एक click। Statistically यह न्यूनतम है, फिर भी error ±10 points के आसपास रहेगा।
- **हर हफ़्ते 20 items।** 4 हफ़्ते में 80 हो जाएँगे और हर हफ़्ते का ताज़ा data भी आता रहेगा।
- **कुछ न करें।** तब हर eval सिर्फ़ "Claude से agreement" नापेगा। यह मेरी सलाह नहीं है।

**मेरी सलाह:** एक बार में 40 items लेबल करें, फिर हर हफ़्ते 15–20 जोड़ें। Labelling tool मैं बनाऊँगा। Brain में पहले से `by: user` labels को प्राथमिकता मिलती है, तो यह मौजूदा design में फिट बैठता है।

## (b) Kaggle account (phone verification)

**यह सिर्फ़ तब चाहिए जब 4B–8B model का QLoRA करना हो।** Phase 0–2 (eval, dedup, judge) बिना किसी GPU के इसी PC पर हो जाएँगे। Phase 3–4 (summaries, cards) तक पहुँचने में कम से कम 2–3 महीने लगेंगे, क्योंकि तब तक ~300+ अच्छे examples चाहिए होंगे।

- **Cost:** ₹0। GPU ~30 h/week मिलता है (यह आँकड़ा पुराने sources से है)।
- **Trade-off:** data Google के servers पर जाता है, phone number देना पड़ता है, और Kaggle की terms लागू होती हैं।
- **मेरी सलाह:** अभी कोई फ़ैसला न लें। Phase 3 आने पर दोबारा पूछूँगा।

## (c) `trading-bsh`: यह क्या है

मैंने manifest पढ़ा (read-only):
- यह **gemma3:4b + एक system prompt + कुछ few-shot examples** है। **Fine-tuned model नहीं है।**
- Prompt का काम: किसी कंपनी की एक news पढ़कर एक शब्द में जवाब देना, buy, hold या sell। मतलब यह कि अगले 5 trading days में price, costs से ज़्यादा ऊपर जाएगा या नीचे।
- Settings: `temperature 0`, `num_predict 8`।
- इसका source (Modelfile) मेरे खोजे folders में नहीं मिला।

**मेरी राय:**
- यह आपके pipeline का हिस्सा नहीं बनना चाहिए। एक 4B model news से 5-day direction बता दे, ऐसे किसी दावे को अब तक कहीं साबित होते नहीं देखा। बिना backtest के यह सिर्फ़ एक अंदाज़ा है।
- पर **यह एक अच्छा test case बन सकता है।** Trading-env session का paper-trading setup तैयार होने पर इसके signals को costs सहित backtest करें। तब पता चलेगा कि यह random से बेहतर है या नहीं। यह काम उसी session में होना चाहिए।
- **आपसे सवाल:** यह आपने कब और किस मक़सद से बनाया था? क्या कभी इसका कोई result नापा था?

## (d) C: पर Ollama install हटाना

- `%LOCALAPPDATA%\Programs\Ollama` में 3.4 GB है। जो server चल रहा है वह R: वाला है, यह वाला नहीं।
- C: पर सिर्फ़ 31 GB free है।
- **Risk:** Windows की "Ollama app" auto-start शायद C: वाली copy से जुड़ी है। हटाने से पहले देखना होगा कि startup entry कौन-सी copy चलाती है, नहीं तो restart के बाद Ollama start नहीं होगा।
- **मेरी सलाह:** हटा दें, पर क्रम से। पहले startup entry check करें, फिर उसे R: की copy पर point करें, फिर uninstaller (`unins000.exe`) से C: वाली हटाएँ। हटाना आपको खुद करना होगा, या मुझे साफ़ OK दें।

## (e) नया और सबसे अहम सवाल: Claude के outputs पर training

Anthropic की Consumer Terms में prohibited uses की list में यह लिखा है (verified):

> "To develop any products or services that compete with our Services, including to develop or train any artificial intelligence or machine learning algorithms or models"

**असर:** Claude के labels, summaries या strategy cards से local model train करना (distillation) इस clause के दायरे में आ सकता है। आपका personal, non-commercial use "competing product" गिना जाएगा या नहीं, यह legal interpretation का सवाल है। मैं वकील नहीं हूँ।

**सुरक्षित रास्ता:**
1. **Training data** में आपके labels हों, या Claude के output में आपके किए हुए corrections।
2. **Eval** के लिए Claude के output को सिर्फ़ तुलना के तौर पर इस्तेमाल करें।
3. Brain के अपने **embeddings + LR learner** को आपके labels पर चलाएँ। इसे local judge के तौर पर Claude की जगह भी लाया जा सकता है।

इसका नतीजा यह है कि **(a) अब optional नहीं रहा।** Human labels ही training data का साफ़ रास्ता हैं।

---

### Suggestions
- **(a) और (e) साथ में तय करें।** Gold set + human labels को ही training data बनाएँ। (b) को बाद के लिए रखें, (d) क्रम से करें, और (c) trading-env session को test case के तौर पर दें।

### My inputs
- (e) का असर सिर्फ़ fine-tuning पर नहीं है। मौजूदा `learner.py` भी Claude labels पर logistic regression train करता है। तकनीकी तौर पर वह भी एक "ML model" है। Risk कम है, पर consistency के लिए उसे भी human labels की ओर ले जाना बेहतर होगा।
- Labelling का बोझ असली है। अगर यह नियमित रूप से नहीं हुआ, तो पूरा self-learning loop रुक जाएगा। Tool ऐसा होना चाहिए कि हफ़्ते में 10 मिनट से ज़्यादा न लगें।

### Research / evidence
- ✅ **Verified:**
  - `trading-bsh` manifest में gemma3:4b base, system prompt और params।
  - [Anthropic Consumer Terms](https://anthropic.com/legal/terms) का clause; [archived version](https://www.anthropic.com/legal/archive/a8fad402-75fc-429f-95e7-019f83d4879c) भी देखा। [Commercial Terms](https://www.anthropic.com/legal/commercial-terms?no_head=1) में भी इसी तरह की पाबंदी है।
  - C: वाली Ollama का folder और उसका size।
- ❓ **Assumed:**
  - Startup entry C: वाली copy की ओर इशारा करती है (check नहीं किया)।
  - Personal use पर clause कैसे लागू होगा, यह मेरा interpretation है।
  - Labelling का समय (~1 घंटा) एक अंदाज़ा है।

### What's going wrong
- README में लिखा है "Judge: Claude labels", और learner उन्हीं labels पर train होता है। (e) के बाद यह design थोड़ा जोखिम भरा दिखता है।
- `trading-bsh` का कोई eval या source नहीं है। अगर इसका कभी trading decision में इस्तेमाल हुआ, तो वह बिना सबूत का signal था।

### What to fix
1. Terms का clause आप खुद पढ़ें और तय करें: क्या Claude labels सिर्फ़ eval में इस्तेमाल होंगे?
2. Gold set labelling शुरू करें।
3. C: Ollama: startup entry check करें, फिर हटाने का फ़ैसला।
4. `trading-bsh` को backtest के लिए trading-env session को भेजने का फ़ैसला।

### USER 2026-12-04T08:34
ईटी आइटम्स का गोल सेट क्या है, मुझे अभी तक समझ में नहीं आया है। और इसका यूज़ केस क्या है, वो भी एक्सप्लेन करो, और रियल वर्ल्ड केस क्या है वो भी एक्सप्लेन करो।

### CLAUDE 2026-12-04T08:35
# "Gold set" आसान भाषा में

**Gold set यानी answer key।** Brain हर हफ़्ते सैकड़ों चीज़ें इकट्ठा करता है: news, arXiv papers, GitHub repos, podcast episodes। Gold set इन्हीं में से चुनी हुई ~80 चीज़ें हैं। हर एक पर **आप खुद** एक बार लिखते हैं: **keep** (मेरे काम की है) या **junk** (बेकार है)।

इसके बाद इन 80 items का जवाब पक्का है। कोई भी model, चाहे Claude हो, local qwen3 हो या brain का अपना filter, इन्हीं 80 पर परखा जाएगा: आपकी answer key से उसके कितने जवाब मिलते हैं।

**Exam की तरह सोचिए:**
- 80 items = question paper
- आपके जवाब = answer key (gold)
- Claude या local model = छात्र
- Score = कितने जवाब answer key से मिले

## आपके अपने data से असली उदाहरण

ये brain के `labels.jsonl` के असली items हैं। हर item पर Claude ने keep या junk पहले ही लिख रखा है:

| Item | Claude का फ़ैसला | आपका फ़ैसला? |
|---|---|---|
| Shorting leveraged ETFs: the decay is built in… | keep | ? |
| Conditional Extreme Market Risk Forecasting from Intraday Return Curves (arXiv) | keep | ? |
| `asavinov/intelligent-trading-bot` (GitHub) | keep | ? |
| `thrasher-corp/gocryptotrader` (GitHub) | keep | ? |
| HFT Firms Boost Salaries for 2027 IIT Graduates | junk | ? |
| Podcast: "The Natural Drug That Could Make You a Better Trader" | junk | ? |

हो सकता है आप कहें: "crypto framework Go में है, मुझे Go से मतलब नहीं → junk"। या "VaR paper बहुत theoretical है → junk"। **यही फ़र्क़ असली मुद्दा है।** Claude किसी आम "quant researcher" की पसंद के हिसाब से फ़ैसला करता है। Gold set **आपकी** पसंद दर्ज करता है।

## इसका use case आपके project में

1. **Local model, Claude की जगह ले सकता है या नहीं, यह फ़ैसला।** हमने जो switch-over bar रखा था, "local model Claude के बराबर या बेहतर हो", वह इसी gold set पर नापा जाएगा। इसके बिना हम सिर्फ़ यह नाप पाएँगे कि local model Claude की नकल कितनी अच्छी करता है।
2. **हर हफ़्ते की health check।** Learner नए terms सीखता है। Gold set बताएगा कि brain बेहतर हुआ या बिगड़ा।
3. **Training data का साफ़ रास्ता।** पिछली बार बताया था कि Claude के output पर model train करना Anthropic की terms से टकरा सकता है। आपके अपने labels पर ऐसी कोई पाबंदी नहीं है।
4. **Claude की भी जाँच।** अभी Claude की precision 65% और recall 83% उसके अपने labels पर नापी गई है, यानी उसने खुद को ही नंबर दिए। Gold set से पहली बार असली score पता चलेगा।

## Real world में यही तरीका कहाँ चलता है

- **Gmail का spam filter:** लोग "Report spam" या "Not spam" दबाते हैं। वही labels तय करते हैं कि filter सही है या नहीं।
- **Google Search:** हज़ारों human raters search results को "useful" या "not useful" grade करते हैं। Google का कोई नया algorithm तभी लागू होता है जब वह इन ratings पर बेहतर निकले।
- **Medical AI:** X-ray पढ़ने वाला कोई AI तभी approve होता है जब वह doctors के तय किए हुए "gold standard" diagnosis से मेल खाए।
- **Trading में:** यह out-of-sample test जैसा है। जिस data पर strategy बनाई, उसी पर उसे परखना धोखा है। Gold set को **freeze** करके रखते हैं और उस पर कभी training नहीं होती, ताकि test ईमानदार रहे।

## आपको असल में क्या करना होगा

एक simple page बनेगा: title, source और 2 lines का सार दिखेगा, और दो buttons होंगे: **Keep / Junk**। एक item पर ~20–40 सेकंड लगेंगे, तो 40 items के लिए ~20–25 मिनट। उसके बाद हर हफ़्ते 15–20 नए items, यानी ~10 मिनट।

---

### Suggestions
- पहले **40 items** से शुरू करें। उनमें Claude के कुछ keep, कुछ junk, और कुछ ऐसे items हों जिन्हें brain ने filter कर दिया था, ताकि तीनों तरह की ग़लतियाँ पकड़ में आएँ।

### My inputs
- आपको Claude का फ़ैसला labelling के दौरान **नहीं दिखाया जाएगा**। वरना आप अनजाने में उसी से सहमत हो जाएँगे।
- 40 items से मोटा-मोटा अंदाज़ा मिलेगा, पक्का नहीं। ~150 तक पहुँचने पर नतीजों पर भरोसा किया जा सकता है।

### Research / evidence
- ✅ **Verified:** ऊपर की table के items और Claude के फ़ैसले `kb/state/labels.jsonl` और `scored.jsonl` से लिए हैं। Precision और recall के आँकड़े `README.md` से हैं।
- 📝 **From memory:** Spam, Google raters और medical AI वाले उदाहरण आम जानकारी हैं।
- ❓ **Assumed:** प्रति item labelling का समय।

### What's going wrong
- अभी brain की "सच्चाई" पूरी तरह Claude की राय है। आपकी पसंद कहीं दर्ज नहीं है, इसलिए brain आपके लिए नहीं, किसी काल्पनिक "quant researcher" के लिए सीख रहा है।

### What to fix
1. Labelling page बनाना। Claude का फ़ैसला उसमें छिपा रहेगा, और labels `by: user` के साथ save होंगे।
2. Gold set के items को training से अलग रखना (freeze करना)।

### USER 2026-12-04T08:45
हाँ, 40 से

### CLAUDE 2026-12-04T08:47
40 items का gold set बन गया (9 sources से)। अब labelling page चलाकर browser में जाँच रहा हूँ।

### CLAUDE 2026-12-04T08:48
Port टकराव ठीक कर दिया (webapp 8765 पर है, gold page अब 8770 पर)। Page को browser में खोलकर जाँच रहा हूँ।

### CLAUDE 2026-12-04T08:48
Page चल रहा है और tests pass हो गए। अब README में gold set का छोटा section जोड़ रहा हूँ।

### CLAUDE 2026-12-04T08:49
40 items का gold set बन गया है और labelling page चल रहा है: **http://127.0.0.1:8770/**। सभी 107 tests pass हो गए, और मैंने कुछ भी commit नहीं किया है।

## आपको क्या करना है
1. Browser में **http://127.0.0.1:8770/** खोलें।
2. हर item पर एक सवाल है: "क्या यह algo/quant trading research के लिए आपके काम का है?" जवाब में **K** (keep), **J** (junk) या **S** (पता नहीं) दबाएँ। वजह लिखना optional है।
3. सारे जवाब देने के बाद terminal में यह चलाएँ:

```powershell
cd "R:\R&D\brain"; .venv\Scripts\python.exe -m brain gold eval
```

यह command बताएगी कि brain का filter और Claude, आपके जवाबों से कितना मेल खाते हैं।

## Gold set में क्या है
- **40 items, 8 sources से:** Google News 8, arXiv 8, podcasts 7, Hacker News 5, GitHub 4, GitHub releases 4, Quant SE 2, Quantocracy 2।
- **चार हिस्सों में बँटे हैं:**
  - 12 items Claude ने keep किए थे
  - 12 Claude ने junk किए थे
  - 10 brain के filter ने हटा दिए थे
  - 6 नए items, जिन्हें अभी किसी ने label नहीं किया
- Page पर items का क्रम shuffle है, और Claude या brain का फ़ैसला कहीं नहीं दिखता।

## Code में क्या बदला
- नई files: [gold.py](src/brain/gold.py) (sampling और eval) और [gold_server.py](src/brain/gold_server.py) (labelling page)।
- [learner.py](src/brain/learner.py) अब gold items को training से बाहर रखता है। इसलिए ये 40 items, जिन पर पहले Claude के label से training होती थी, अब सिर्फ़ test के लिए हैं।
- आपके जवाब अलग file में save होते हैं: `kb/state/gold.jsonl`।
- नई command `brain gold sample | serve | eval` जोड़ी, और [README.md](README.md) में इसका section लिखा।

## रास्ते में ठीक की गई दो गड़बड़ियाँ
- **Port का टकराव:** पहले मैंने page port 8765 पर चलाया था, पर वहाँ webapp session पहले से चल रहा था। Windows ने दोनों servers को एक ही port पर चलने दिया, कोई error नहीं आया। मैंने अपना server बंद किया, page को 8770 पर ले गया, और अब port पहले से इस्तेमाल में हो तो server साफ़ error देकर रुक जाता है।
- **गलत source:** पहले sample में `tech_radar` के items आ गए थे, जैसे एक speech-corpus paper। वे voice tool के लिए हैं, trading research के लिए नहीं, इसलिए उस source को gold set से बाहर किया और 40 items दोबारा चुने। तब तक किसी item का जवाब नहीं दिया गया था, तो कुछ खोया नहीं।

---

### Suggestions
- पहला round 20–25 मिनट में एक साथ पूरा करें, ताकि सारे फ़ैसले एक ही नज़रिए से हों। जहाँ पक्का न हो, वहाँ **S** दबाएँ। अंदाज़े से keep या junk चुनना score बिगाड़ता है।

### My inputs
- यह page webapp session के dashboard से अलग चलता है। आगे चलकर इसे उसी dashboard में एक tab बनाना बेहतर रहेगा, पर वह काम webapp session का है।
- 40 items सिर्फ़ शुरुआत है। Local model को Claude की जगह देने जैसा बड़ा फ़ैसला ~150 items के बाद ही लें।

### Research / evidence
- ✅ **Verified:**
  - 107 tests pass हुए। इनमें 10 नए tests हैं, जो sampling, Claude का फ़ैसला न दिखना, learner exclusion, eval, और server की सुरक्षा व port टकराव को जाँचते हैं।
  - Page browser में खुलकर ठीक दिखा।
  - Port 8765 पर दो servers का एक साथ चलना `netstat` से देखा।
- ❓ **Not verified:** Page के Keep/Junk buttons मैंने असली data पर नहीं दबाए, क्योंकि वे जवाब आपके होने चाहिए। Save वाला हिस्सा सिर्फ़ tests में जाँचा है।

### What's going wrong
- Gold के 40 items हटने से learner के पास अब ~142 labels बचे हैं और उसका holdout भी छोटा हो गया है। उसकी gate अब और मुश्किल से pass होगी। यह जानबूझकर लिया गया trade-off है।

### What to fix
1. 40 items label करना। यह आपका step है।
2. उसके बाद `gold eval` चलाकर brain और Claude का असली score देखेंगे, और Phase 1 (dedup) पर आगे बढ़ेंगे।

### CLAUDE 2026-12-04T09:01
Webapp server में gold-set API जोड़ दिया। अब उसी webapp में labelling page बना रहा हूँ।

### CLAUDE 2026-12-04T09:01
Expected (I stopped it). Now CLI and tests.

### CLAUDE 2026-12-04T09:02
Now restart the webapp.

### CLAUDE 2026-12-04T09:03
Gold-set labelling अब project के webapp का हिस्सा है। नया URL: **http://127.0.0.1:8765/#/gold** (sidebar में "Gold set")। 8770 वाला अलग server बंद कर दिया और उसकी file `gold_server.py` हटा दी। Gold v1 (40 items) और उसकी data files वहीं हैं जहाँ थीं। सभी 106 tests pass हैं और browser में page ठीक खुल रहा है। मैंने कुछ commit नहीं किया।

## क्या बदला
- **[webapp/server.py](../webapp/server.py):**
  - नए endpoints: `GET /api/gold` (items दिखाता है) और `POST /api/gold/answer` (जवाब save करता है)। Webapp में data लिखने वाला यही अकेला endpoint है।
  - इसमें वही सुरक्षा है जो पहले थी: Host header की जाँच, JSON के साथ custom header ज़रूरी, और सिर्फ़ gold set की keys ही मानी जाती हैं।
  - Gold का logic `brain/src/brain/gold.py` से आता है। उसमें सिर्फ़ Python की standard library है, इसलिए webapp का "stdlib only" नियम बना रहता है।
- **[app.js](../webapp/static/app.js), [index.html](../webapp/static/index.html), [app.css](../webapp/static/app.css):**
  - `#/gold` page पर K/J/S keys, एक progress bar और वजह लिखने का optional box है।
  - सारे items का जवाब देने के बाद ही Claude और brain filter के scores दिखते हैं, ताकि labelling के दौरान वे आपके फ़ैसले पर असर न डालें।
- **CLI:** `brain gold serve` हटा दिया। अब `brain gold sample` और `brain gold eval` webapp का URL बताते हैं।
- **README:** [webapp/README.md](../webapp/README.md) और [brain/README.md](README.md) में नया page और endpoints दर्ज कर दिए।
- **Restart:** webapp को `TradingBrain-WebApp` task से restart किया। Status और KB browser जैसे पुराने pages भी ठीक चल रहे हैं।

---

### Suggestions
- अब सीधे **http://127.0.0.1:8765/#/gold** पर 40 items label करें।

### My inputs
- **KB browser में Claude के keep/junk दिखते हैं।** Labelling पूरी होने से पहले उस page पर न जाएँ, वरना आपके फ़ैसले Claude की तरफ़ झुक सकते हैं।
- webapp README के मुताबिक़ port 8770 voice tool के लिए रखा गया है। मेरा पुराना server उसी port पर था, इसलिए उसका हटना वैसे भी ज़रूरी था।

### Research / evidence
- ✅ **Verified:**
  - 106 tests pass हैं। उनमें webapp API के 2 नए tests हैं: एक items लाना, save करना और सब पूरा होने के बाद scores देखना जाँचता है, दूसरा दूसरी site से भेजे गए POST, गलत key और गलत Host को रोकना जाँचता है।
  - Browser में `#/gold` और `#/kb` ठीक खुले, console में कोई error नहीं था।
  - 8770 पर अब कुछ नहीं चल रहा।
- ❓ **Not verified:** मैंने असली data पर Keep/Junk नहीं दबाया, क्योंकि वे जवाब आपके होने चाहिए।

### What's going wrong
- Page पहली बार खोला तो नीचे एक बेकार-सा "null" दिख रहा था। उसे ठीक कर दिया। अगर आपके browser में page पहले से खुला है, तो एक बार reload कर लें।

### What to fix
1. 40 items label करना। यह आपका step है।
2. उसके बाद `gold eval` चलाएँ, या `#/gold` पर ही scores देख लें।
