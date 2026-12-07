# Setting up Ollama locally

session `7ad70c82-d479-4281-972e-b7f51c5b537a` | 2026-12-04T05:45 -> 2026-12-04T10:52 (UTC) | 43 messages

### USER 2026-12-04T05:45
How I can setup the ollama on local machine for developer and R&D?

### CLAUDE 2026-12-04T05:46
You don't need to install Ollama. It's already installed and running on this machine, so the job is to tune what you have, not set it up from scratch.

## What's on this machine now

| Item | Current state |
|---|---|
| Program | `R:\PersonalProject\CEH\ollama\app\ollama.exe`, version 0.33.3 (the server reports the same version) |
| Models | `OLLAMA_MODELS=R:\PersonalProject\CEH\.ollama\models`, 14 models: qwen3:8b, qwen3-coder:30b, llama3.1:8b, gemma3:4b, nomic-embed-text and others |
| Hardware | i7-14700K, 32 GB RAM, **no NVIDIA GPU**. Intel UHD 770 only, so models run on the **CPU** |
| Settings | `OLLAMA_HOST=0.0.0.0:11434`, `KEEP_ALIVE=30m`, `NUM_PARALLEL=2`, `FLASH_ATTENTION=1` |
| On C: | 1.89 GB in `%LOCALAPPDATA%\Ollama\updates_v2` (a downloaded app update) |

## A good setup for development and R&D

**1. Allow access from this computer only.** It's currently set to `0.0.0.0`, so anyone on your network can use it.
```powershell
[Environment]::SetEnvironmentVariable('OLLAMA_HOST','127.0.0.1:11434','User')
```

**2. Set a default context length** for working with long notes and reports. This uses more RAM.
```powershell
[Environment]::SetEnvironmentVariable('OLLAMA_CONTEXT_LENGTH','8192','User')
```
Restart the Ollama app after changing either setting.

**3. Install the Python client with the cache on R:**
```powershell
$env:UV_CACHE_DIR='R:\R&D\.cache\uv'; uv add ollama pydantic
```

**4. Use it from code.** Set `temperature` to 0 and use a JSON schema so the output is repeatable:
```python
from ollama import chat
from pydantic import BaseModel

class Note(BaseModel):
    topic: str
    claims: list[str]

r = chat(model="qwen3:8b",
         messages=[{"role": "user", "content": "Extract claims: ..."}],
         format=Note.model_json_schema(), options={"temperature": 0})
print(Note.model_validate_json(r.message.content))
```
Any tool that supports OpenAI can also connect through `http://127.0.0.1:11434/v1`.

**5. Use these commands to manage models:**
- `ollama ps` shows what is loaded in memory.
- `ollama rm <name>` removes a model you don't use.
- A `Modelfile` creates a custom model with a fixed system prompt. Your `trading-bsh` model is one of these.

**On another machine:** run the installer with `OllamaSetup.exe /DIR="R:\path"` and set `OLLAMA_MODELS` to a folder on R: **before** the first `ollama pull`.

---

**Suggestions:** Make the two fixes I've asked about, then use **qwen3:8b** for extracting data to JSON and **nomic-embed-text** for searching `kb/`. qwen3-coder:30b is a mixture-of-experts model that uses only about 3B parameters per step, so it may still be fast enough on the CPU. Time it on your own tasks before relying on it.

**My inputs:** Running on the CPU is fine for summarising and extracting, which can run in batches overnight. It is slow for chat with long contexts. The Dec 2 voice tests also found that gemma3:4b translated text and changed its meaning, while qwen3:8b was acceptable. Choose models by testing them on your own data, not by benchmark scores.

**Research / evidence:**
- **Verified on the machine:** the install path, the version, the model list, the settings, the GPU and RAM, and the C: usage.
- **Checked in the project:** the R:-only storage rule in memory, and the Dec 2 session log about how the models did.
- **From memory, not tested here:** the token speeds, `/DIR=`, the `/v1` endpoint and the `format` schema option.

**What's going wrong:**
- Binding to `0.0.0.0` with no login lets anyone on your network run, pull or delete models.
- The 1.89 GB update on C: breaks your R:-only rule, and the C: drive is short of space.
- The Dec 2 log recorded Ollama 0.40.19, but it reports 0.33.3 today. That note or this version may be wrong.
- An LLM is not a trading signal. Using one to make price or trade decisions invites hallucination and overfitting.

**What to fix:**
1. Bind Ollama to localhost.
2. Remove `updates_v2` and turn off automatic updates in the Ollama app.
3. Set `OLLAMA_CONTEXT_LENGTH`.
4. Remove the models you don't use.

### USER 2026-12-04T05:48
Localhost only

### CLAUDE 2026-12-04T05:48
The server came back with 0 models. My restart didn't carry over your other Ollama settings, so it fell back to the default model folder on C:. I'll restart it again with all your saved settings.

### CLAUDE 2026-12-04T05:49
The model folder setting was already correct, so something else is wrong. I'll check the server log.

### USER 2026-12-04T05:49
[Request interrupted by user for tool use]

### CLAUDE 2026-12-04T06:04
No response requested.

### USER 2026-12-04T06:30
continue;

### CLAUDE 2026-12-04T06:30
The models are safe: 14 manifests and 36.9 GB still on R:. Next I'll read the server log.

### CLAUDE 2026-12-04T06:31
Ollama is now limited to this computer, but it shows 0 models after the restart. Your models are safe, and one setting fixes this.

**What's done (verified):**
- `OLLAMA_HOST` is set to `127.0.0.1:11434` in your user settings.
- The server listens only on `127.0.0.1`. When I tried your network address (`172.21.224.1:11434`), the connection was refused.

**What went wrong:**
- The Ollama app keeps its own settings in `%LOCALAPPDATA%\Ollama\db.sqlite`. Its model-folder setting is `C:\Users\Developerpc-Rahul\.ollama\models`.
- The app passes that path to the server instead of your `OLLAMA_MODELS` setting. The server log shows the C: path now and the R: path before my restart.
- Why the R: path was used before is unclear. A restart from your login session may behave differently from my restart.
- Your 14 models (36.9 GB) are still in `R:\PersonalProject\CEH\.ollama\models`. Nothing was downloaded to C: (the C: model folder is 0 GB).

**Effect until this is fixed:** anything that calls Ollama will get "model not found", including the voice tool's Clean mode, which uses qwen3:8b. If you pull a model now, it will download to C:.

**Two ways to fix it:**
- **Yes, fix it:** I close the app, back up `db.sqlite`, change only the model-folder setting to the R: path, restart the app, and check that all 14 models appear.
- **Or do it yourself:** open the Ollama app, go to **Settings → Model location**, and choose `R:\PersonalProject\CEH\.ollama\models`.

---

**Suggestions:** Change the model folder in the app's settings, not just in the environment variable, so it survives updates and reboots.

**My inputs:** The app also has an "Expose Ollama to the network" setting, which is off. That matches the localhost-only choice. If you ever run Docker or WSL tools that call Ollama, they won't reach it anymore.

**Research / evidence:**
- **Verified:** the address Ollama listens on, the refused network connection, the server logs (current and previous), the settings database (read only), and the model folder contents.
- **Assumed:** that the app's setting overrides the environment variable. The logs and database point to this, but I haven't confirmed it from Ollama's documentation.

**What's going wrong:** My first restart did not load your saved settings. Separately, the app's own setting points to C:, which breaks your R:-only storage rule.

**What to fix:**
1. Point the app's model folder to R:.
2. Then remove the 1.89 GB update download on C: and turn off automatic updates in the app.

### USER 2026-12-04T06:43
मुझे तुम्हारा क्वेश्चन समझ में नहीं आया है। अगर जितने भी ओलामा मॉडल्स हैं वो यूज़ नहीं हो रहे तो उन सभी को डिलीट कर दो और डिस्क फ्री कर दो।

### CLAUDE 2026-12-04T06:44
मॉडल्स ख़राब या बेकार नहीं हुए हैं। मेरे Ollama restart करने से उनका रास्ता छिप गया, इसलिए Ollama अभी उन्हें नहीं देख पा रहा। इस वजह से सब कुछ delete करना सही नहीं होगा, इसलिए मैंने अभी कुछ delete नहीं किया।

**मेरे सवाल का मतलब, आसान भाषा में:**
- आपके 14 मॉडल्स (36.9 GB) `R:` drive पर सुरक्षित रखे हैं।
- Ollama app की अपनी एक setting गलती से `C:` का फ़ोल्डर देख रही है। वहाँ कुछ नहीं है, इसलिए list में "0 models" दिख रहा है।
- मैं पूछ रहा था कि क्या मैं यह setting वापस `R:` पर कर दूँ। ऐसा करने से सारे मॉडल्स फिर से दिखने और चलने लगेंगे।

**सब delete करने से पहले ये बातें जान लीजिए:**
1. **जगह `R:` पर खाली होगी, `C:` पर नहीं।** मॉडल्स `R:` पर हैं और वहाँ पहले से 178 GB खाली है। आपकी असली दिक़्क़त `C:` drive है। वहाँ Ollama का 1.89 GB का update पड़ा है, जिसे हटाया जा सकता है।
2. **कुछ मॉडल्स दोबारा नहीं मिल पाएँगे।** `trading-bsh`, `ceh-tutor`, `ceh-recon`, `english-tutor`, `english-tutor-v2` और `blender-builder` आपके अपने बनाए मॉडल्स हैं। ये internet से दोबारा download नहीं होते। delete होने के बाद ये हमेशा के लिए चले जाएँगे।
3. **यह project qwen3:8b इस्तेमाल करता है।** Voice tool का "Clean mode" इसी मॉडल से चलता है।

**मेरी सलाह:** मॉडल्स delete न करें। इसके बजाय ये तीन काम करें:
- (क) Ollama की setting वापस `R:` पर करें, ताकि मॉडल्स फिर से चलें।
- (ख) `C:` से 1.89 GB का update हटाएँ।
- (ग) अगर `R:` पर भी जगह चाहिए, तो सिर्फ़ वे मॉडल्स हटाएँ जिनकी दोबारा ज़रूरत न हो, जैसे `qwen3-coder:30b` (17.3 GB, जिसे बाद में दोबारा download किया जा सकता है)।

---

**Suggestions:** पहले (क) और (ख) करें। (ग) के लिए हर मॉडल का नाम लेकर अलग से फ़ैसला करें।

**My inputs:** आपके अपने बनाए मॉडल्स हटाने से पहले उनकी Modelfile (`ollama show --modelfile <name>`) सँभालकर रख लेना अच्छा रहेगा।

**Research / evidence:** मॉडल्स का आकार, उनकी जगह (`R:`) और `C:` पर पड़ा update, ये सब मैंने पिछली जाँच में खुद देखे हैं। यह अंदाज़ा है कि ये 6 मॉडल्स आपके बनाए हुए हैं: इनके नाम Ollama की public library के किसी मॉडल से मेल नहीं खाते। इसकी पुष्टि अभी नहीं की है।

**What's going wrong:** "मॉडल्स इस्तेमाल नहीं हो रहे" वाली बात सही नहीं है। वे बस अभी छिपे हुए हैं।

**What to fix:** आप बताइए कि कौन-सा काम करूँ:
1. **"(क)+(ख) करो"**: setting वापस `R:` पर, और `C:` से 1.89 GB का update हटाना।
2. **"सब delete करो"**: अगर आप फिर भी सारे 14 मॉडल्स हमेशा के लिए हटाना चाहते हैं, तो साफ़ लिखिए। यह वापस नहीं हो सकता।

### USER 2026-12-04T06:46
ऐसा ओला में मॉडल फाइंड करो कि जो फ्री हो, ओपन सोर्स हो, और अगर उस मॉडल में कुछ मॉडिफिकेशन करने हैं तो वो कर पाए, प्लस उसमें डेवलपर्स के हिसाब से सारे चेंजेस पॉसिबल हो, उनके लॉजिक्स चेंज करना पॉसिबल हो। सीपीयू पे अगर मेरे पास काली लिनक्स सिस्टम है जो 2 GB रैम पे चल रही है, उस पे भी अगर इजीली रन करना है तो कर सकूँ। और अगर और उसकी स्पीड और एक्यूरेसी मैक्सिमम हो, और जिस हिसाब से अभी क्लॉड के आंसर्स एकदम एक्यूरेटली होते हैं, मॉडिफिकेशन, अंडरस्टैंडिंग, ब्रेन वर्किंग, सारी चीज़ें अच्छे से एक्यूरेटली वर्क कर रही है, उस हिसाब से वो वाले लोकल होस्ट पे चल रहे ओलामा की भी हो।

### CLAUDE 2026-12-04T06:47
## सीधा जवाब: 2 GB RAM वाले Kali के लिए **`qwen3.5:0.8b-q8_0`** लें

| शर्त | `qwen3.5:0.8b-q8_0` |
|---|---|
| फ़्री और open source | हाँ, **Apache-2.0** licence है। इसे बदल सकते हैं, आगे बाँट सकते हैं और commercial काम में भी इस्तेमाल कर सकते हैं |
| बदलाव (modification) | हो सकता है। तरीक़े नीचे दिए हैं |
| 2 GB RAM पर चलेगा? | हाँ। Download लगभग **1.0 GB** है, इसलिए OS के लिए जगह बचती है |
| Tools / thinking | दोनों हैं। Context 256K तक हो सकता है, पर 2 GB पर इसे 2048 पर ही रखें |

**`qwen3.5:2b` क्यों नहीं:** यह अच्छा मॉडल है। उदाहरण के लिए MMLU-Pro पर इसका score 55 है, जबकि 0.8b का 30। लेकिन इसका सबसे छोटा रूप (`2b-q4_K_M`) भी 1.9 GB का है। 2 GB RAM में Kali खुद 0.5 से 1 GB लेता है, इसलिए यह मॉडल या तो swap में जाकर बहुत धीमा चलेगा या crash हो जाएगा। **Gemma 4** का सबसे छोटा रूप 4.3 GB का है, इसलिए वह भी नहीं चलेगा।

## साफ़-साफ़ बात: "Claude जैसी accuracy" यहाँ नहीं मिलेगी
0.8B मॉडल Claude से हज़ारों गुना छोटा है। इसकी समझ, reasoning, coding और लंबे निर्देश मानने की क्षमता काफ़ी कमज़ोर है। यह आत्मविश्वास से ग़लत जवाब भी देगा। मॉडल को सिखाने (fine-tuning) से यह किसी **एक काम** में बेहतर हो सकता है, पर हर काम में Claude जैसा नहीं बनेगा। 2 GB RAM पर कोई भी मॉडल यह नहीं कर सकता।

## "Logic बदलना" कैसे होगा (आसान से कठिन की ओर)
1. **Modelfile:** इसमें system prompt, temperature और context तय करते हैं। आपका `trading-bsh` भी इसी तरह बना है।
   ```
   FROM qwen3.5:0.8b-q8_0
   PARAMETER num_ctx 2048
   SYSTEM """आप Kali security सहायक हैं। छोटे, सटीक जवाब दें।"""
   ```
   इसे बनाने का command:
   ```powershell
   ollama create kali-helper -f Modelfile
   ```
2. **RAG:** अपने notes या documents से जवाब दिलवाना। Accuracy बढ़ाने का यह सबसे असरदार तरीक़ा है।
3. **LoRA fine-tune:** मॉडल को अपने data पर सिखाना। Apache licence इसकी इजाज़त देता है। यह Kali पर नहीं होगा। इसके लिए इस PC (32 GB RAM) या किसी GPU की ज़रूरत होगी।
4. **Code बदलना:** Ollama और llama.cpp दोनों open source हैं, इसलिए इनका code भी बदला जा सकता है।

## Kali (2 GB) पर ये settings रखें
- `OLLAMA_NUM_PARALLEL=1` और `OLLAMA_KEEP_ALIVE=5m`।
- 1 से 2 GB का swap या zram चालू रखें।
- Thinking mode बंद रखें। Model card के अनुसार 0.8B thinking mode में बार-बार एक ही सोच में फँस जाता है।
- Ollama install करने के लिए official script (`ollama.com/install.sh`) Kali पर आप ख़ुद चलाइए।

---

**Suggestions:** सबसे अच्छा तरीक़ा यह है कि भारी काम इसी PC के बड़े मॉडल (`qwen3:8b` या `qwen3-coder:30b`) से कराएँ और Kali से इन्हें **SSH tunnel** के ज़रिए इस्तेमाल करें। Kali पर 0.8b को सिर्फ़ offline backup की तरह रखें।

**My inputs:** हमने अभी Ollama को सिर्फ़ इसी PC तक सीमित (localhost) किया था। SSH tunnel से वह setting बदले बिना Kali से इसे सुरक्षित तरीक़े से इस्तेमाल किया जा सकता है। 2 GB पर speed का अंदाज़ा 10 से 20 tokens/sec है। यह मैंने test नहीं किया है।

**Research / evidence:**
- **Verified:** Ollama tags पेज पर sizes देखे और Hugging Face card पर licence और benchmark देखे। Sources: [Ollama qwen3.5 tags](https://ollama.com/library/qwen3.5/tags), [Ollama gemma4 tags](https://ollama.com/library/gemma4/tags), [Qwen3.5-0.8B card](https://huggingface.co/Qwen/Qwen3.5-0.8B)।
- **Blogs से (कम भरोसेमंद):** [HF blog](https://huggingface.co/blog/daya-shankar/open-source-llm-models-to-run-locally), [localaimaster](https://localaimaster.com/blog/small-language-models-guide-2026), [insiderllm](https://insiderllm.com/guides/qwen-3-5-small-models-9b-beats-30b/)।
- **Assumed:** RAM और speed के अंदाज़े। इनमें से कुछ भी test नहीं किया।

**What's going wrong:** इस बार की माँग में "2 GB RAM" और "Claude जैसी accuracy" एक-दूसरे के ख़िलाफ़ जाती हैं। साथ ही, इस PC पर Ollama का model folder अभी भी C: की तरफ़ है। इसलिए अभी कोई मॉडल download किया तो वह भरे हुए C: drive पर जाएगा।

**What to fix:**
1. पहले model folder को R: पर ठीक करना होगा।
2. उसके बाद `qwen3.5:0.8b-q8_0` download करके आपके असली काम पर उसकी speed और accuracy test करनी होगी।

### USER 2026-12-04T06:49
यस, फिक्स एंड टेस्ट वाला ऑप्शन सही है, बट मेरा क्वेश्चन है कि ये सारी चीज़ें ये प्रोजेक्ट जिस फ़ोल्डर में है वहाँ पे ही सेट करना, ताकि मेरे लिए भी फाइंड करना इजी हो जाए। और इसके अलावा जितने भी और प्रोजेक्ट्स, इन शॉर्ट मुझे एक ऐसा सेटअप तो नहीं, एक ऐसा फ़ोल्डर बना दो जो सेंट्रल ओलामा के तौर पे काम करे। अगर मैं कोई भी प्रोजेक्ट्स में काम कर रहा हूँ और मुझे ओलामा की ज़रूरत पड़ रही है तो मैं वहाँ से ही पिक कर लूँ। और ये फ़ोल्डर कहाँ पे बनाओगे वो मैं तुम्हें नहीं बता सकता, क्योंकि मुझे भी अभी इतना पता नहीं है। बट सी ड्राइव पे तो बनाना ही मत, बाकी के सारे ड्राइव्स तुम चेक कर लो। बेस्ट पाथ कौन सा रहेगा वो तुम फाइंड करके मुझे सजेस्ट करो, उसके बाद हम कंफर्म करते कि कहाँ पे वो सारी चीज़ें सेंट्रल ओलामा सेटअप होगा। और मुझे और एक चीज़ पूछनी थी कि ये जो सेंट्रल ओलामा सेटअप होगा, अगर मुझे उससे मूव करना है, मॉडिफाई करना है, कि अगर यहाँ कोई और सिस्टम पे भी सेटअप करना है, कि ये मेरा पीसी है, अगर मुझे लैपटॉप पे चलाना है, मैकबुक में चलाना है, या फिर विंडोज़ में चलाना है, या फिर वर्चुअल बॉक्स लिनक्स में चलाना है, तो वो भी मैं कर पाऊँ, तो उसके लिए भी रेडी रहना।

### CLAUDE 2026-12-04T06:50
## सुझाव: central Ollama फ़ोल्डर `R:\ollama` में बनाएँ

**C: छोड़कर बाकी drives की जाँच:**

| Drive | किस तरह की disk | ख़ाली जगह | मेरी राय |
|---|---|---|---|
| **R:** | NVMe SSD (तेज़) | 178 GB | ✅ **सबसे सही।** आपके सारे projects यहीं हैं और मॉडल्स पहले से यहीं रखे हैं |
| F: | वही NVMe SSD (R: और F: एक ही physical disk के हिस्से हैं) | 100 GB | ठीक है, पर इसमें installers और बाकी चीज़ें भरी पड़ी हैं |
| D:, G: | HDD (धीमी) | 471 / 439 GB | ❌ इन पर 5 GB का मॉडल load होने में लगभग 30 सेकंड लगेंगे, SSD पर 2-3 सेकंड। यहाँ सिर्फ़ backup रखें |

**`R:\R&D` के अंदर क्यों नहीं:** फ़ोल्डर के नाम में `&` है, जिससे कई scripts और shell commands गड़बड़ा जाते हैं। साथ ही, central फ़ोल्डर किसी एक project का हिस्सा नहीं होना चाहिए। इसलिए फ़ोल्डर `R:\ollama` में बनेगा, और `R:\R&D` में एक note रख दूँगा कि Ollama कहाँ है, ताकि आपको ढूँढना आसान रहे।

## फ़ोल्डर की बनावट

```
R:\ollama\
  app\         Ollama का Windows program
  models\      सारे मॉडल्स; यह हिस्सा हर OS पर एक जैसा चलता है
  modelfiles\  आपके custom मॉडल्स की Modelfiles (trading-bsh, ceh-tutor आदि)
  config\      ollama.env, जिसमें सारी settings एक जगह रहेंगी
  setup\       setup-windows.ps1, setup-linux.sh, setup-mac.sh
  scripts\     test, backup और नया मॉडल बनाने के scripts
  README.md    सब कुछ कैसे चलाना है, इसका विवरण
```

## दूसरी मशीन पर ले जाना (laptop, MacBook, Windows, VirtualBox Linux)
- **`models\` फ़ोल्डर हर OS पर एक जैसा रहता है।** इसे copy करें, उस मशीन पर `OLLAMA_MODELS` इस फ़ोल्डर पर set करें, और काम हो जाएगा।
- **Program हर OS के लिए अलग होता है।** इसलिए `setup\` में हर OS के लिए एक script रहेगी, जो Ollama install करके वही settings लगा देगी।
- **Custom मॉडल्स** `modelfiles\` से किसी भी मशीन पर `ollama create` चलाकर दोबारा बन जाएँगे।
- **VirtualBox Linux या 2 GB वाला Kali:** मॉडल्स copy करने के बजाय इसी PC का Ollama **SSH tunnel** से इस्तेमाल करना बेहतर रहेगा। इससे Ollama बाकी network के लिए बंद ही रहेगा।

## आप "हाँ" कहेंगे तो मैं ये काम करूँगा
1. Ollama का program `R:\ollama\app` में दोबारा install करूँगा।
2. मॉडल्स `R:\ollama\models` में move करूँगा। ये एक ही drive पर हैं, इसलिए move तुरंत हो जाएगा और दोबारा download नहीं करना पड़ेगा।
3. Ollama app की model-folder setting ठीक करूँगा, ताकि सारे 14 मॉडल्स फिर से दिखें।
4. Custom मॉडल्स की Modelfiles सँभालकर `modelfiles\` में रखूँगा।
5. `qwen3.5:0.8b-q8_0` download करके उसकी speed और जवाबों की गुणवत्ता test करूँगा।
6. पुरानी copies (`F:\Ollama` 3 GB, C: पर 3.3 GB, और C: पर 1.89 GB का update) delete **नहीं** करूँगा। इन्हें हटाने से पहले आपसे अलग से पूछूँगा।

---

**Suggestions:** `R:\ollama` पर ही setup करें। बड़े backup के लिए D: पर इस फ़ोल्डर की एक copy रखें।

**My inputs:** अभी जो Ollama चल रहा है, वह `R:\PersonalProject\CEH` नाम के दूसरे project के अंदर install है। अगर उस project को कभी हटाया गया, तो आपके बाकी सारे projects का Ollama भी साथ में चला जाएगा। Central फ़ोल्डर बनाने से यह ख़तरा ख़त्म हो जाएगा।

**Research / evidence (सब verified):**
- सारी drives का आकार, ख़ाली जगह और disk का प्रकार देखा।
- तीन Ollama installs मिले:
  - R:\PersonalProject\CEH (0.33.3, जो अभी चल रहा है और Windows में registered है)
  - F:\Ollama (पुराना, 0.31.1)
  - C:\...\Programs\Ollama (3.3 GB)
- Startup और Start-menu shortcuts देखे।

**What's going wrong:** Windows के PATH और Start menu में अभी भी C: वाले पुराने Ollama की entry है, जिससे ग़लत version चल सकता है। पुरानी copies कुल मिलाकर लगभग 8 GB जगह ले रही हैं, जिसमें से 5.2 GB C: पर है।

**What to fix:**
1. Central फ़ोल्डर बनाना और model folder ठीक करना।
2. PATH और shortcuts ठीक करना।
3. आपकी मंज़ूरी के बाद पुरानी copies हटाना।

### USER 2026-12-04T06:52
Yes, R:\ollama

### CLAUDE 2026-12-04T06:56
## अभी तक क्या हुआ

**सब कुछ हटा दिया गया (verified):**
- C: से Ollama का हर हिस्सा हटा दिया: पुराना program, update, settings, temp फ़ाइलें और shortcuts। **C: पर कुल 5.19 GB जगह ख़ाली हुई।**
- `F:\Ollama` हटाया (3.03 GB) और CEH के अंदर का Ollama program uninstall किया (2.76 GB)।
- PATH से Ollama की entries और सारी `OLLAMA_*` settings हटा दीं।
- **इस समय PC पर Ollama installed नहीं है।** इसलिए voice tool का Clean mode भी नहीं चलेगा।

**सुरक्षित रखा गया:**
- 14 मॉडल्स (36.9 GB) अभी भी `R:\PersonalProject\CEH\.ollama\models` में हैं।
- सबका backup `R:\ollama\backup\` में है:
  - हर मॉडल की recipe (Modelfile)
  - पुरानी settings, जिसमें Ollama app की chat history भी है
  - पुरानी env और PATH values
- `english-tutor`, `english-tutor-v2` और `qwen05b-base` के weights अनोखे हैं। ये शायद fine-tune किए गए हैं, इसलिए **इन्हें delete करने से पहले ज़रूर सोचें।** बाकी custom मॉडल्स सिर्फ़ prompt से बने हैं और recipe से दोबारा बन जाएँगे।

## आपने तय किया
- **उपयोग:** चारों काम। Coding agent, browser chat, projects के लिए API, और Kali/दूसरी मशीनें।
- **Interface:** दोनों setup करके test करेंगे। एक Claude Code + Ollama, दूसरा OpenCode/Aider जैसा open-source agent।

## "Memory" का मतलब, आसान भाषा में
Claude आपके साथ "समझदारी से" इसलिए काम करता है क्योंकि मॉडल के अलावा उसके पास ये चीज़ें भी हैं:

| हिस्सा | Claude में अभी | Central Ollama में क्या होगा |
|---|---|---|
| **स्थायी निर्देश** | `CLAUDE.md` में लिखा होता है कि कैसे काम करना है | `R:\ollama\brain\AGENTS.md`, जो हर project पर लागू होगा |
| **Project के निर्देश** | हर project का अपना `CLAUDE.md` | हर project में एक छोटी फ़ाइल, जो global निर्देशों में जुड़ जाएगी |
| **याद (memory)** | आपकी पसंद, जैसे "C: पर कुछ मत रखो" | `brain\memory\`, जिसमें हर बात एक अलग छोटी फ़ाइल होगी |
| **Skills** | तैयार workflows | `brain\skills\`, यानी तैयार prompts और scripts |
| **Hooks** | जैसे यह "discussion mode" | Agent में लगने वाले नियम |
| **ज्ञान (RAG)** | फ़ाइलें पढ़कर जवाब देना | आपके notes और kb का search index |

**Ollama खुद इनमें से कुछ भी याद नहीं रखता।** वह सिर्फ़ मॉडल चलाता है। ये सारी फ़ाइलें `R:\ollama` में रखी जाएँगी।

**Git क्यों:** इससे हर बदलाव का इतिहास रहेगा, और कोई ग़लती हो तो पुराना version वापस लाया जा सकेगा। Laptop, MacBook या VirtualBox पर `git clone` करते ही वही निर्देश, memory और setup scripts वहाँ भी मिल जाएँगे। मॉडल्स बहुत बड़े हैं, इसलिए वे git में नहीं जाएँगे; उनका backup D: पर रहेगा।

**Claude Code + Ollama का एक फ़ायदा:** उसमें यह पूरा memory और निर्देश वाला system पहले से बना है। Local मॉडल लगाते ही यह सब अपने-आप मिल जाएगा। OpenCode भी `AGENTS.md` पढ़ता है, इसलिए दोनों agents एक ही "brain" फ़ोल्डर से काम कर सकते हैं।

---

**Suggestions:** Memory और settings `R:\ollama` में git के साथ रखें, और एक ही `brain\` फ़ोल्डर को दोनों agents के साथ इस्तेमाल करें।

**My inputs:** CPU पर local मॉडल के साथ Claude Code धीमा चलेगा, क्योंकि उसका system prompt बहुत लंबा है। उसके लिए `qwen3-coder:30b` चाहिए होगा। 0.8b मॉडल agent के काम के लिए बहुत कमज़ोर है।

**Research / evidence:**
- **Verified:** Ollama v0.14 से Anthropic API को support करता है, इसलिए Claude Code इसके साथ चल सकता है। Sources: [Ollama docs](https://docs.ollama.com/api/anthropic-compatibility), [Ollama blog](https://ollama.com/blog/claude)।
- **Verified नहीं:** `ollama launch claude` command की पुष्टि सिर्फ़ एक third-party mirror ([lzw.me](https://lzw.me/docs/ollama/en/api/anthropic-compatibility.html)) से हुई। एक [GitHub issue](https://github.com/anthropics/claude-code/issues/51239) में local मॉडल के साथ Claude Code के अटक जाने की रिपोर्ट है।

**What's going wrong:** "सारी चीज़ें हटा दो" से मॉडल्स भी हट सकते थे, जिनमें fine-tune किए गए मॉडल्स भी हैं। मैंने इसका ध्यान रखा और मॉडल्स नहीं हटाए। अभी Ollama installed नहीं है, इसलिए जो projects इस पर निर्भर हैं वे बंद हैं।

**What to fix:**
1. Memory का design तय करें।
2. Ollama को `R:\ollama\app` में नए सिरे से install करें।
3. तय करें कि पुराने मॉडल्स में से कौन-से रखने हैं।

### USER 2026-12-04T06:59
Yes, use git

### CLAUDE 2026-12-04T06:59
Characters ठीक हो गए। अब global निर्देश (brain), config, setup scripts और README लिखता हूँ।

### CLAUDE 2026-12-04T07:01
Central Ollama का ढाँचा `R:\ollama` में git के साथ बन गया है। Ollama का program अभी install नहीं किया है।

## `R:\ollama` में क्या बना
```
R:\ollama\
  brain\AGENTS.md       सारे local agents के लिए global निर्देश (C: पर कुछ नहीं रखना, privacy, साफ़ जवाब)
  brain\memory\         याद रखने लायक बातें: storage के नियम, machines, कौन-सा मॉडल किस काम का
  brain\skills\         तैयार workflows के लिए जगह
  modelfiles\           आपके 7 custom मॉडल्स की recipes, किसी भी मशीन पर चलने लायक
  weights\              3 fine-tuned मॉडल्स के weights (1.48 GB), git में नहीं
  config\ollama.env     settings: सिर्फ़ इसी PC से connection, context 8192, एक समय पर एक request
  config\models.txt     किन मॉडल्स को download करना है (अभी सिर्फ़ qwen3.5:0.8b-q8_0)
  setup\                Windows, Linux/Kali/VirtualBox और Mac के setup scripts
  README.md             नई मशीन पर setup कैसे करना है, और projects से इसे कैसे जोड़ना है
```

**Git:** repo बन गया है और 21 फ़ाइलें tracking के लिए जुड़ गई हैं, पर **commit अभी नहीं किया।** बड़ी या निजी चीज़ें git से बाहर हैं: app, models, weights और backup (जिसमें आपकी पुरानी keys और chat history है)।

**रास्ते में ठीक की गई चीज़ें:**
- पुरानी recipes में मॉडल का रास्ता इसी PC के blob path पर था। उसे public नाम में बदला, जैसे `FROM gemma3:4b`, ताकि recipe किसी भी मशीन पर काम करे।
- Training examples में ख़राब हुए अक्षर (`â€”`) ठीक किए।

## Install के बारे में
- **क्या download होगा:** `OllamaSetup.exe`, ollama.com से (फ़ाइल GitHub releases से आती है), **1.89 GB**। यह `R:\ollama\.download` में आएगा, C: पर नहीं।
- **Install से पहले जाँच:** script पहले installer का digital signature जाँचेगी।
- **फिर script ये काम करेगी:**
  - Ollama को `R:\ollama\app` में install करेगी।
  - Settings लगाएगी।
  - `qwen3.5:0.8b-q8_0` download करेगी (लगभग 1 GB)।
  - 7 custom मॉडल्स दोबारा बनाएगी।
- **इसके बाद test होगा:** मॉडल्स कहाँ से लोड हो रहे हैं, कनेक्शन सिर्फ़ इसी PC से हो रहा है या नहीं, और जवाब कितनी तेज़ी से आते हैं।

---

**Suggestions:** Install के बाद पुराने मॉडल्स **move** करें, download नहीं। `R:\PersonalProject\CEH\.ollama\models` उसी drive पर है, इसलिए move तुरंत हो जाएगा और 36.9 GB दोबारा download नहीं करने पड़ेंगे। इसके बाद पहला git commit करें।

**My inputs:**
- `trading-bsh` मॉडल news पढ़कर buy/sell/hold बताता है। इसके examples में label कभी-कभी ग़लत लगते हैं, जैसे RBI penalty वाली ख़बर पर "sell" बैंक के लिए नहीं, किसी और के लिए है। मॉडल को इसी तरह के examples से सिखाया गया है, इसलिए यह भरोसेमंद signal नहीं है। `AGENTS.md` में इसलिए यह नियम लिखा है कि मॉडल का output असली पैसे के फ़ैसले के लिए नहीं है।
- Kali से connect करने के लिए इस PC पर OpenSSH Server चालू करना होगा।

**Research / evidence:**
- **Verified:** installer का size (1.89 GB) और कहाँ से आता है; git में कौन-सी फ़ाइलें tracked हैं; weights की copy; recipes का रूपांतरण।
- **याद से, test नहीं किया:** installer के `/DIR` और `/VERYSILENT` options। Linux और Mac scripts भी अभी test नहीं हुए हैं।

**What's going wrong:** Ollama app अपनी छोटी settings फ़ाइल और logs फिर भी `%LOCALAPPDATA%` (C:) में रखेगा। Auto-update चालू रहा तो update भी C: पर download होगा। Install के बाद app में auto-update बंद करना होगा।

**What to fix:**
1. Install करना।
2. पुराने मॉडल्स move करना।
3. Auto-update बंद करना।
4. पहला git commit।

### USER 2026-12-04T07:03
Yes, install

### CLAUDE 2026-12-04T07:03
Installer download हो रहा है (1.89 GB)। पूरा होते ही install अपने-आप चलेगा, और फिर मैं जाँच करूँगा।

### USER 2026-12-04T08:52
install होने के बाद पुराने मॉडल्स भी move कर दो

### CLAUDE 2026-12-04T08:52
ठीक है, install पूरा होते ही पुराने मॉडल्स move कर दूँगा। मेरी योजना में यह step पहले से था।

**क्रम यह रहेगा:**
1. Install पूरा होने के बाद देखूँगा कि Ollama सही जगह (`R:\ollama\models`) से मॉडल्स पढ़ रहा है और सिर्फ़ इसी PC से connection ले रहा है।
2. Ollama को कुछ पल के लिए बंद करूँगा।
3. `R:\PersonalProject\CEH\.ollama\models` के सारे 14 मॉडल्स (36.9 GB) `R:\ollama\models` में move करूँगा। दोनों फ़ोल्डर एक ही drive पर हैं, इसलिए यह तुरंत होगा और कुछ भी दोबारा download नहीं होगा।
4. पुरानी जगह पर एक link छोड़ दूँगा, ताकि CEH project का कोई script पुराना path ढूँढे तो भी काम करे।
5. Ollama दोबारा चालू करके देखूँगा कि 14 मॉडल्स दिख रहे हैं या नहीं।

Download अभी background में चल रहा है। पूरा होने की सूचना मुझे अपने-आप मिल जाएगी।

### USER 2026-12-04T08:53
how I can use the for coding?

### CLAUDE 2026-12-04T08:53
Coding के लिए तीन तरीक़े हैं। आपका PC सिर्फ़ CPU पर चलता है, इसलिए **speed तरीक़ा चुनने में सबसे बड़ी बात है।** Install अभी background में चल रहा है, इसलिए नीचे के commands उसके पूरा होने के बाद काम करेंगे।

## 1. Claude Code को local model के साथ चलाना (वही interface, skills और memory)
अपना असली Claude Code खराब न हो, इसके लिए settings **सिर्फ़ उस terminal window** में लगाएँ:
```powershell
$env:ANTHROPIC_BASE_URL='http://127.0.0.1:11434'; $env:ANTHROPIC_AUTH_TOKEN='ollama'; $env:ANTHROPIC_API_KEY=''; claude --model qwen3-coder:30b
```
- **फ़ायदा:** files पढ़ना और बदलना, commands चलाना, CLAUDE.md, hooks, सब वैसा ही रहेगा।
- **दिक़्क़त:** Claude Code हर बार बहुत लंबा system prompt भेजता है (हज़ारों tokens)। CPU पर इसे पढ़ने में **हर बार एक मिनट या उससे ज़्यादा** लग सकता है। Ollama भी इसके लिए बड़े context की सलाह देता है, और इससे RAM ज़्यादा लगेगी। 30b मॉडल अकेला लगभग 17 GB लेता है।

## 2. Aider (terminal में pair programmer, CPU पर ज़्यादा practical)
```powershell
$env:UV_CACHE_DIR='R:\R&D\.cache\uv'; uv tool install aider-chat
```
```powershell
$env:OLLAMA_API_BASE='http://127.0.0.1:11434'; aider --model ollama_chat/qwen3-coder:30b
```
- इसका prompt छोटा है, इसलिए यह तेज़ चलता है।
- यह git-aware है: हर बदलाव अपने-आप commit होता है, इसलिए गलत बदलाव वापस लेना आसान है।
- आप ख़ुद चुनते हैं कि यह कौन-सी files देखे (`/add file.py`)।

## 3. VS Code में Continue extension (autocomplete और chat)
- **Autocomplete:** `qwen2.5-coder:1.5b`। यह छोटा है, इसलिए CPU पर भी लगभग तुरंत suggestions देता है।
- **Chat:** `qwen3-coder:30b`।
- **Provider:** `ollama` चुनें, address `http://127.0.0.1:11434`।

## कौन-सा मॉडल किस काम के लिए
| काम | मॉडल |
|---|---|
| Agent या बड़े बदलाव | `qwen3-coder:30b` (MoE है, हर token पर लगभग 3B parameters ही चलते हैं, इसलिए CPU पर ठीक-ठाक speed) |
| Autocomplete | `qwen2.5-coder:1.5b` |
| जल्दी के छोटे सवाल | `qwen2.5-coder:7b` |

ये तीनों आपके पुराने मॉडल्स में पहले से हैं। Move होने के बाद तुरंत मिल जाएँगे।

---

**Suggestions:** Aider + `qwen3-coder:30b` से शुरू करें। Install और move पूरा होने के बाद मैं इसी PC पर तीनों तरीक़ों की असली speed माप सकता हूँ: पहला जवाब आने में कितने सेकंड लगते हैं और प्रति सेकंड कितने tokens आते हैं। उसके बाद फ़ैसला करना आसान रहेगा।

**My inputs:** Local मॉडल छोटे और साफ़ काम अच्छे से करता है, जैसे एक function, एक test, या किसी error की व्याख्या। कई files वाले refactor या मुश्किल debugging में यह Claude से काफ़ी पीछे रहेगा। एक व्यावहारिक तरीक़ा: रोज़ के छोटे काम local मॉडल से, और मुश्किल काम Claude से।

**Research / evidence:**
- **Verified:** Ollama का `/v1/messages` endpoint, जिससे Claude Code जुड़ सकता है ([Ollama docs](https://docs.ollama.com/api/anthropic-compatibility), [Ollama blog](https://ollama.com/blog/claude))।
- **याद से, verify नहीं किया:** Aider और Continue के commands, और Ollama की बड़े context वाली सलाह का सही आँकड़ा।
- **अंदाज़ा:** CPU पर speed के आँकड़े। मापना अभी बाकी है।

**What's going wrong:** Local मॉडल लगाने से Claude जैसी गुणवत्ता नहीं आएगी। सिर्फ़ interface वैसा रहेगा, "दिमाग़" छोटा है। एक [GitHub issue](https://github.com/anthropics/claude-code/issues/51239) में local मॉडल के साथ Claude Code के अटक जाने की रिपोर्ट भी है।

**What to fix:** Install और move पूरा होने दें, फिर speed test करें। उसके नतीजे के आधार पर `R:\ollama\scripts\` में हर तरीक़े के लिए एक-click launcher (`claude-local.ps1`, `aider-local.ps1`) बना दूँगा।

### USER 2026-12-04T08:55
हाँ, speed test के बाद launchers बना दो

### CLAUDE 2026-12-04T08:55
ठीक है। Speed test और launchers बनाना भी काम की सूची में जोड़ दिया है।

Install अभी background में चल रहा है। पूरा होने की सूचना मिलते ही ये काम इसी क्रम में करूँगा:
1. Install की जाँच
2. पुराने मॉडल्स move करना
3. 0.8b मॉडल का test
4. Custom मॉडल्स दोबारा बनाना
5. Coding मॉडल्स का speed test: पहला जवाब आने में कितना समय लगता है और प्रति सेकंड कितने tokens आते हैं
6. Speed test में जो तरीक़ा व्यावहारिक निकलेगा, उसके launchers `R:\ollama\scripts\` में बनाना

Launchers सिर्फ़ उसी terminal window की settings बदलेंगे। आपका असली Claude Code वैसा ही रहेगा।

### USER 2026-12-04T08:56
ठीक है, install होने का इंतज़ार करता हूँ

### CLAUDE 2026-12-04T08:56
ठीक है। आपको कुछ करने की ज़रूरत नहीं है।

Install पूरा होते ही मैं अपने-आप आगे बढ़ूँगा: पहले install की जाँच, फिर पुराने मॉडल्स move, custom मॉडल्स दोबारा बनाना, speed test, और आख़िर में launchers। सब पूरा होने पर नतीजे एक साथ बताऊँगा।

अगर बीच में कुछ अटका, जैसे installer का signature ग़लत निकला या कोई मॉडल नहीं दिखा, तो वहीं रुककर आपसे पूछूँगा।

### USER 2026-12-04T08:56
install हुआ क्या?

### CLAUDE 2026-12-04T08:56
User asks for progress; read the output file.

### CLAUDE 2026-12-04T09:02
## freellm.net असल में क्या है

**यह कोई मुफ़्त Claude नहीं है।** यह एक **directory** है, यानी उन AI APIs की list और तुलना जिनका free tier है: Google Gemini, Groq, NVIDIA NIM, OpenRouter आदि (31 providers, 500+ मॉडल)। Site अपनी शर्तों में ख़ुद लिखती है कि वह कोई मॉडल host या चलाती नहीं है, सिर्फ़ links और setup guides देती है। इसकी कमाई ads और $4.99 से $29.99 वाले "Plus" plan से होती है, और Plus में भी सिर्फ़ ads हटते हैं, कोई मॉडल नहीं मिलता।

**Claude Code के बारे में site ख़ुद क्या कहती है:**
- इसका Claude Code setup OpenRouter के ज़रिए है, और उसी page पर लिखा है: *"Only paid Anthropic Claude models are supported"*।
- यानी Claude मॉडल वहाँ भी **पैसे देकर** ही मिलता है।
- Site की FAQ भी मानती है कि Anthropic का कोई स्थायी free Claude API tier नहीं है।

## Videos और blogs जो "मुफ़्त Claude Code" बताते हैं, उनका सच
वे **Claude Code नाम का tool** इस्तेमाल करते हैं, पर उसके पीछे **Claude नहीं, कोई दूसरा मुफ़्त मॉडल** जोड़ देते हैं, जैसे Gemini, Kimi, GLM, DeepSeek, या Ollama का local मॉडल। ठीक यही काम हम अभी आपके PC पर Ollama के साथ कर रहे हैं।

- **Interface Claude Code का** होता है: files, commands, skills सब वैसे ही।
- **"दिमाग़" दूसरे मॉडल का** होता है, इसलिए समझ और accuracy Claude वाली नहीं होती।

"कभी कोई AI tool ख़रीदना नहीं पड़ेगा" वाला दावा भ्रामक है:
- Free tiers पर रोज़ और प्रति मिनट की सीमाएँ हैं, जैसे 200 requests/day या 40 requests/minute। एक coding session में ये जल्दी ख़त्म हो जाती हैं।
- ये free tiers कभी भी बदल या बंद हो सकते हैं।
- कई free providers आपके prompts और code को log करते हैं या उन पर अपने मॉडल train करते हैं।

---

**Suggestions:** Cloud free tiers की जगह अपना **local Ollama** इस्तेमाल करें, जो अभी बन रहा है। यह सच में मुफ़्त और private है, और इस पर कोई सीमा नहीं है। Cloud free tier सिर्फ़ उस code के लिए इस्तेमाल करें जो public हो सकता है।

**My inputs:**
- आपका trading और R&D code निजी है। उसे free cloud APIs पर भेजना जोखिम है।
- Site का "Vault" आपकी API keys अपने पास रखता है। Privacy policy में साफ़ नहीं लिखा कि वे keys कैसे सुरक्षित रखी जाती हैं। **वहाँ keys न रखें।**

**Research / evidence:**
- **Verified:** freellm.net के 6 pages पढ़े: home, config, about, terms, privacy, pricing।
- **नहीं पढ़े:** FAQ, contact, refund policy।
- **Verify नहीं हो सका:** NVIDIA NIM या Groq से Claude Code चलने का site का दावा। Config page इसका समर्थन नहीं करता।

**What's going wrong:**
- Site चलाने वाली कंपनी का नाम, पता या legal entity कहीं नहीं दिया।
- "Free alternative" वाली heading और page का अपना text आपस में मेल नहीं खाते।
- Videos में "free Claude Code" कहना आधा सच है: tool मुफ़्त है, Claude मॉडल नहीं।

**What to fix:** अपनी कोई भी API key किसी third-party site के Vault या dashboard में न डालें।

---

## Ollama setup की स्थिति
- ✅ `R:\ollama\app` में version 0.40.21 install हुआ। यह सिर्फ़ इसी PC से connection लेता है, और auto-update बंद है।
- ✅ पुराने 14 मॉडल्स `R:\ollama\models` में move हो गए और Ollama को दिख रहे हैं। पुरानी जगह पर link छोड़ा है।
- ✅ C: पर Ollama का अब लगभग 0 GB है।
- ⚠️ **एक गड़बड़ बाकी है:** Ollama app अपने-आप server शुरू नहीं कर पा रहा। अभी server मैंने अलग से चालू किया है। अगर PC restart हुआ, तो Ollama अपने-आप शायद नहीं चलेगा। इसे ठीक करना बाकी है।
- ⚠️ PC में अभी सिर्फ़ **9.5 GB RAM ख़ाली** है। `qwen3-coder:30b` को लगभग 17 GB चाहिए, इसलिए उसके speed test से पहले कुछ programs बंद करने पड़ेंगे।
- ⏳ `qwen3.5:0.8b-q8_0` download हो रहा है। पूरा होते ही test, custom मॉडल्स, speed test और launchers का काम आगे बढ़ाऊँगा।

### CLAUDE 2026-12-04T09:41
Claude Code का local-model test background में चल रहा है। Claude Code का prompt बहुत लंबा होता है, इसलिए पहला जवाब आने में कुछ मिनट लग सकते हैं। नतीजा आते ही बताऊँगा।

**अब तक के speed test के नतीजे (इसी PC पर मापे गए):**

| मॉडल | Load | पढ़ने की speed | लिखने की speed | पहला जवाब (छोटा prompt) | पहला जवाब (~4000 tokens) |
|---|---|---|---|---|---|
| qwen3.5:0.8b | 1.1 s | 459 tok/s | 51 tok/s | 1.8 s | – |
| qwen2.5-coder:1.5b | 1.3 s | 540 tok/s | 45 tok/s | 1.9 s | – |
| qwen2.5-coder:7b | 4.8 s | 111 tok/s | 11 tok/s | 7.6 s | 38 s |
| **qwen3-coder:30b** | 25 s | 111 tok/s | **18 tok/s** | 28 s | – (लगभग 35 s का अंदाज़ा, मापा नहीं) |

**`R:\ollama\scripts\` में बने launchers:**
- `claude-local.ps1`: Claude Code को local मॉडल के साथ चलाता है। यह `coder-32k` इस्तेमाल करता है, जो 7b मॉडल का 32K-context वाला रूप है और अभी बनाया है।
- `aider-local.ps1`: Aider को `qwen3-coder:30b` के साथ चलाता है। Aider पहली बार चलाने पर ही install होगा, और उससे पहले आपसे पूछेगा। Install `R:\ollama\tools` में होगा।
- `ollama-start.ps1`: Server चालू करता है, अगर पहले से नहीं चल रहा।
- `speedtest.ps1`: Speed दोबारा मापने के लिए। नतीजे `logs\speedtest.csv` में जुड़ते जाते हैं।

**ठीक की गई बात:** पहले कई मॉडल्स एक साथ memory में बने रहते थे, इसलिए RAM भर गई थी। अब settings में तय है कि एक समय में सिर्फ़ एक मॉडल memory में रहेगा। इसके बाद 19.6 GB RAM ख़ाली है।

### CLAUDE 2026-12-04T09:58
Claude Code का दूसरा test (इस बार context सीमा 30000 tokens set करके) अभी चल रहा है। नतीजा आते ही पूरी स्थिति बताऊँगा।

### CLAUDE 2026-12-04T09:59
Central Ollama `R:\ollama` में चल रहा है, और Claude Code ने local मॉडल से सही जवाब दिया। अभी दो काम बाकी हैं: PC restart पर Ollama अपने-आप शुरू होना, और git का पहला commit।

## Test के नतीजे
- **Claude Code + local मॉडल (`coder-32k`):** ✅ दोनों बार "LOCAL OK" जवाब आया। Claude Code का prompt लगभग 22K tokens का है और 32K सीमा में पूरा आ जाता है। Context सीमा 30000 set करने के बाद 1M वाली चेतावनी भी चली गई। अब सिर्फ़ एक सूचना आती है कि Claude Code यह मॉडल नाम नहीं पहचानता; इससे काम पर कोई असर नहीं पड़ता।
- **Speed (इसी PC पर मापी):**

| मॉडल | लिखने की speed | पहला जवाब | काम |
|---|---|---|---|
| qwen3.5:0.8b | 51 tok/s | 2 s | छोटे काम, Kali |
| qwen2.5-coder:1.5b | 45 tok/s | 2 s | Autocomplete |
| qwen2.5-coder:7b | 11 tok/s | 8 s (4K prompt पर 38 s) | Claude Code (`coder-32k`) |
| **qwen3-coder:30b** | **18 tok/s** | 28 s | Aider, सबसे अच्छा coder |

## उपयोग कैसे करें
किसी भी project फ़ोल्डर में:
```powershell
R:\ollama\scripts\claude-local.ps1
```
Git वाले project में:
```powershell
R:\ollama\scripts\aider-local.ps1
```
Aider पहली बार चलाने पर पूछेगा कि उसे install करना है या नहीं। Install `R:\ollama\tools` में होगा।

## रास्ते में मिली और ठीक की गई बातें
- पहले कई मॉडल्स एक साथ memory में बने रहते थे, इसलिए 30b के लिए RAM नहीं बचती थी। अब settings में तय है कि एक समय में सिर्फ़ एक मॉडल memory में रहेगा (`OLLAMA_MAX_LOADED_MODELS=1`)।
- नए version को पुराने format वाले 6 और मॉडल्स दिखे: `trading-research`, उसके v1/v3/v4 और v4-llama31, और `codexarix-sql`। **इनके system prompts की फ़ाइलें पहले से ग़ायब थीं।** ये अभी सिर्फ़ base मॉडल की तरह चलते हैं, यानी इनके अपने निर्देश खो चुके हैं। जितना बचा था उसकी recipe `modelfiles\` में रख दी है।
- `english-tutor` ने एक test में ग़लत सुधार दिया: "I have gone to the market yesterday" (सही है "I went")।

---

**Suggestions:** Startup shortcut को `ollama-start.ps1` पर बदलें, ताकि PC restart होने पर Ollama अपने-आप शुरू हो। उसके बाद `R:\ollama` का पहला git commit करें। 33 फ़ाइलें tracking के लिए तैयार हैं। **क्या commit कर दूँ?**

**My inputs:**
- 30b मॉडल load होने के बाद सिर्फ़ 1.5 GB RAM बचती है। Chrome या कोई दूसरा भारी program चल रहा हो तो PC धीमा पड़ जाएगा।
- Claude Code में पहला जवाब आने में कुछ मिनट लगते हैं। रोज़ के coding काम के लिए Aider ज़्यादा practical रहेगा।

**Research / evidence:**
- **Verified (इसी PC पर चलाकर):** सारे speed नतीजे, Claude Code का "LOCAL OK", 32K context वाला मॉडल, और recipes से मॉडल दोबारा बनना।
- **Docs से:** `CLAUDE_CODE_MAX_CONTEXT_TOKENS` setting ([Claude Code docs](https://code.claude.com/docs/en/model-config))। यह जानकारी docs के एक summary से मिली, पूरा text नहीं पढ़ा। फिर भी test में चेतावनी गायब हो गई, इसलिए यह काम कर रही है।

**What's going wrong:**
- Ollama app अपने-आप server शुरू नहीं कर पाता। इसकी असली वजह अभी नहीं मिली। अभी server `ollama-start.ps1` से चल रहा है।
- Aider launcher अभी test नहीं हुआ, क्योंकि Aider install नहीं है।
- Linux और Mac वाले setup scripts भी अभी test नहीं हुए हैं।

**What to fix:**
1. Startup shortcut बदलना।
2. Git commit।
3. ग़ायब prompts वाले 6 मॉडल्स पर फ़ैसला: रखें या हटाएँ।
4. पुरानी जगह (`R:\PersonalProject\CEH\.ollama`) पर छोड़ा गया link बाद में हटाना।

### USER 2026-12-04T10:42
Yes, change it

### CLAUDE 2026-12-04T10:42
That change was my own (the one-model limit), so the file is fine. Now I'll add an option to the startup script that also opens the Ollama app, and point the shortcut at the script.

### CLAUDE 2026-12-04T10:43
Startup shortcut बदल दिया है। अब Windows login होते ही Ollama अपने-आप शुरू होगा।

**क्या बदला:**
- पहले shortcut सीधे Ollama app खोलता था, पर app इस PC पर server शुरू नहीं कर पाता।
- अब shortcut एक छिपी हुई (hidden) PowerShell window में `R:\ollama\scripts\ollama-start.ps1 -WithApp` चलाता है। यह पहले आपकी saved settings के साथ server शुरू करता है, फिर tray app खोलता है।
- पुराने shortcut का backup `R:\ollama\backup\Ollama.startup.before.lnk` में है।

**Test (verified):** सारे Ollama processes बंद करके shortcut चलाया। नतीजा:
- Server 2 सेकंड में चालू हो गया और tray app भी खुल गया।
- Connection सिर्फ़ `127.0.0.1` (इसी PC) से लिया जा रहा है।
- Settings सही लगीं: मॉडल्स `R:\ollama\models` से, एक समय में एक ही मॉडल, context 8192।
- 20 मॉडल्स दिख रहे हैं, और allowed origins की list में `*` नहीं है।

---

**Suggestions:** अब `R:\ollama` का पहला git commit करें। 33 फ़ाइलें तैयार हैं: निर्देश, memory, recipes, settings, setup scripts और launchers। मॉडल्स, weights और backup git से बाहर हैं।

**My inputs:**
- असली login पर Windows को PowerShell शुरू करने में कुछ सेकंड ज़्यादा लग सकते हैं, पर नतीजा यही रहेगा।
- अगर आप कभी app की settings से "Start on login" बंद या चालू करते हैं, तो app यह shortcut फिर से अपने exe पर बदल सकता है। तब Ollama login पर अपने-आप चलना बंद कर देगा, और यह shortcut दोबारा ठीक करना होगा।

**Research / evidence:** ऊपर के सारे नतीजे इसी PC पर चलाकर देखे। असली reboot अभी नहीं किया है।

**What's going wrong:** App ख़ुद server क्यों नहीं शुरू कर पाता, इसकी असली वजह अभी नहीं मिली। Shortcut वाला तरीक़ा इस दिक़्क़त से बचने का रास्ता है, उसका इलाज नहीं।

**What to fix:**
1. Git commit।
2. अगली बार PC restart होने पर एक बार देखें कि Ollama अपने-आप चालू हुआ या नहीं।

### USER 2026-12-04T10:51
Yes, commit

### CLAUDE 2026-12-04T10:51
कोई key या secret नहीं मिला, और कोई बड़ी binary फ़ाइल भी शामिल नहीं है। अब commit करता हूँ।

### CLAUDE 2026-12-04T10:52
`R:\ollama` का पहला commit हो गया: **`65f598e`**, "Central Ollama setup for all projects", branch `main` पर 33 फ़ाइलें। कुछ भी uncommitted नहीं बचा।

**Commit में क्या गया:**
- `brain\`: global निर्देश और memory
- `config\`: settings
- `modelfiles\`: custom मॉडल्स की recipes
- `setup\`: Windows, Linux और Mac के setup scripts
- `scripts\`: launchers और start script

Commit से पहले secrets और keys की जाँच की, कुछ नहीं मिला। Models, weights, app, backup और tools git से बाहर हैं।

**Push नहीं हुआ,** क्योंकि repo का कोई remote नहीं है। Laptop या Mac पर यह repo ले जाने के लिए आगे GitHub पर एक **private** repo बनाना होगा। ध्यान दें: `brain\memory` में आपकी मशीनों और projects की जानकारी है, इसलिए यह repo public न करें।

**मॉडल्स का backup:** Models git में नहीं जाते, इसलिए उनका backup अलग से लेना होगा। आपके अपने fine-tune किए weights `R:\ollama\weights` (1.48 GB) में हैं, और ये दोबारा download नहीं हो सकते। इन्हें D: पर copy करके रखें।
