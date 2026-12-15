# Jenkins CI/CD billing और usage

session `2d4bdf89-b822-4f3d-9426-fe1e6ee1d64d` | 2026-12-14T10:54 -> 2026-12-15T04:50 (UTC) | 12 messages

### USER 2026-12-14T10:54
Background (from the session that started this one):
The user earlier had a cost study done for their office's enterprise GitHub Actions bill (report kept at `D:\local-ci\notes\github-actions-cost-report.md`) and is now comparing other CI/CD systems; a parallel session is doing the same for Azure DevOps. This is office research: never write it inside `R:\PersonalProject\...` (those folders are auto-pushed to PUBLIC GitHub repos) and do not edit or commit anything in the current folder `R:\PersonalProject\local-ci-studio`. Do not name any of the user's private projects. Do not publish a claude.ai artifact unless the user asks; keep it as a local file. The user reads Hindi (Devanagari) with English technical terms. Use public documentation only and do not sign in anywhere.

Task:
Research and write a report on Jenkins CI/CD cost ("billing") and usage, for an enterprise team that wants to cut its CI/CD bill.

Cover:
- Jenkins itself is free and open source, so explain where the money actually goes: controller and agent servers (on-prem or cloud VMs), cloud agents (EC2 / Azure VM / Kubernetes plugins, spot instances), storage for artifacts and logs, network, and the people time to run and patch it.
- Paid editions and support: CloudBees CI (and any other current commercial Jenkins offerings) — how they are priced, what is public and what is "contact sales". Use current official pages; give each price with its source link and the date you checked it, and say clearly when no public price exists.
- How to measure usage: build time per job/agent, queue time, executor utilisation, plugins such as Metrics / Prometheus / Build Monitor, cloud cost tags.
- Concrete ways to cut cost: autoscaling and spot agents, idle-agent shutdown, build caching, PR-only and path-based triggers, aborting superseded builds, build discarders/retention, right-sizing executors.
- A short comparison with GitHub Actions billing and with running CI on a local machine, including a simple worked example (e.g. a team running N builds/day of M minutes).

Deliverable: a Markdown report `jenkins-cicd-billing.md` in `D:\local-ci\notes\` (create the folder if missing), written in Hindi with English technical terms, plus a short summary in your final message. Done = report saved, every price sourced and dated.

Shared notes folder for this group of sessions (outside the repo; read siblings' notes there, leave hand-over notes or large findings there instead of pasting them into messages): C:\Users\Developerpc-Rahul\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_df049a15-6d2b-4f2d-995c-4ef090be0971

### CLAUDE 2026-12-14T10:56
कीमतें official APIs से पक्की हो गईं (AWS EC2/S3/data transfer, Azure VM). अब Hindi report लिख रहा हूँ।

### CLAUDE 2026-12-14T10:58
I saved the Jenkins billing report at `D:\local-ci\notes\jenkins-cicd-billing.md`. It is in Hindi with English technical terms, and every price has its source link and a check date of 14 Dec 2026. Nothing in `R:\PersonalProject\local-ci-studio` was changed or committed. I also left a short hand-over note in the shared notes folder.

**Summary**
- **Where the money goes:** Jenkins itself is free (MIT License). The cost is the controller and agent servers, cloud agents, storage and network, plus 4–8 hours a month of someone's time for upgrades and plugins (my estimate).
- **Verified prices:** I took these straight from the official price lists. They are for the US East region only:

  | Item | Price |
  |---|---|
  | AWS c7i.xlarge (4 vCPU) | $0.1785/h |
  | AWS m7i.large | $0.1008/h |
  | Azure D4s v5 | $0.192/h normal, $0.0405/h spot (about 79% less) |
  | S3 storage | $0.023 per GB-month |
  | Internet egress | $0.09/GB |

- **CloudBees CI has no public price.** The product and pricing pages only offer "contact sales" or a custom quote.
  - The AWS Marketplace listing for CloudBees Unify shows $100,000 per 12-month contract for each edition. It is unclear whether that is per seat or a contract minimum, so the report says not to budget on it.
  - CloudBees' own pricing documentation page returned 404.
  - I found no public prices from any other Jenkins support vendor either.
- **How to measure usage:** the Metrics and Prometheus plugins (build time, queue time, executor utilisation) feeding a Grafana dashboard, Build Monitor for status, a disk-usage plugin, and cost tags on the cloud VMs.
- **How to cut cost (12 ways):** the biggest are autoscaling agents on EC2, Azure or Kubernetes, spot agents, and shutting idle agents down after 5–10 minutes instead of the default 30. The rest include aborting superseded builds, path-based triggers, build caching, build retention limits and right-sizing executors.
- **Worked example:** for a team running 100 builds a day of 15 minutes each:

  | Option | Cost per month |
  |---|---|
  | GitHub Actions, 4-core runners | ~$396 |
  | Jenkins, always-on agents | ~$595 |
  | Jenkins, autoscaling agents | ~$221 |
  | Jenkins, spot agents | ~$131 |
  | Local machine you already own (electricity) | ~$14 |

  At 10× that volume, GitHub Actions comes to ~$3,960 against ~$580 for Jenkins on spot agents. So Jenkins only pays off at larger scale; for a small team, GitHub Actions or a local runner is simpler.

**Assumptions in those numbers** (the report states these):
- AWS spot savings of 70% (spot prices vary).
- 30% extra agent time for idle agents.
- Electricity at ₹8/kWh for a 200 W machine.
- AWS's disk (EBS) price is the $0.08/GB-month example from its pricing page; I could not confirm the exact US East figure.
- Reserved-instance discounts and India-region prices are not included.

### USER 2026-12-14T11:35
India region prices bhi add karo report mein

### CLAUDE 2026-12-14T11:35
Report mein India region ke prices add ho gaye hain (`D:\local-ci\notes\jenkins-cicd-billing.md`). Saare figures official AWS aur Azure price APIs se liye hain, 14 Dec 2026 ko check kiye.

**Naya section 1.3 (India region):**
- **AWS Mumbai:** c7i (compute) machines ka rate US East jaisa hi hai, jaise c7i.xlarge $0.1785/h. m7i aur t3 lagbhag 5–8% mehenge hain, jaise m7i.large $0.10605/h.
- **AWS Mumbai storage aur network:** S3 $0.025/GB-month hai. Internet egress $0.1093/GB hai, jo US East se ~21% mehenga hai.
- **Azure Central India:** D4s v5 normal rate par $0.202/h aur spot par $0.0373/h hai, yaani spot ~82% sasta hai.
- **Azure South India:** wahi D4s v5 $0.271/h hai, Central India se ~34% mehenga. Isliye CI agents ke liye Central India behtar hai.

**Worked example, India ke prices par** (100 builds/day × 15 min):

| Option | Kharcha / month |
|---|---|
| AWS Mumbai, autoscaling agents | ~$226 |
| AWS Mumbai, spot agents | ~$136 |
| Azure Central India, spot agents | ~$113 (sabse sasta cloud option) |
| GitHub Actions, 4-core | $396 |

10× scale par AWS Mumbai spot ~$593 aur Azure Central India spot ~$396 hai, jabki GitHub Actions $3,960. Kul milakar India mein Jenkins ka kharcha US East se sirf ~1–2% zyada aata hai.

Report mein ye do cheezein abhi bhi nahi hain, aur limitations section mein likh di hain:
- **GST:** prices mein shamil nahi hai. Rate apne invoice mein dekhna hoga.
- **Mumbai ka EBS (disk) price:** maine confirm nahi kiya.

### USER 2026-12-14T11:36
GST 18% bhi add karke INR mein dikhao

### CLAUDE 2026-12-14T11:37
GST rate (AWS tax page) aur USD→INR rate (₹92.7024, 11 Dec 2026) mil gaye hain; ab report mein INR + GST tables jod raha hoon.

### CLAUDE 2026-12-14T11:37
Report mein ab INR aur 18% GST wale prices bhi hain (`D:\local-ci\notes\jenkins-cicd-billing.md`).

**Kis rate se convert kiya:**
- **Exchange rate:** ₹92.7024 per USD, 11 Dec 2026 ka official RBI/FBIL reference rate ([MSEI archive](https://www.msei.in/markets/Currency/Historical-Data/RBIReferenceRateArchives.aspx)). Ye 14 Dec se pehle ka aakhri working day tha. Asli invoice mein vendor apna conversion rate lagayega.
- **GST 18%:** [AWS India tax page](https://aws.amazon.com/tax-help/india/) ke hisaab se Delhi ke bahar IGST 18% lagta hai, aur Delhi mein CGST 9% + SGST 9%. SEZ buyers par GST nahi lagta.

**Naya section 1.4:** har machine ka ₹/hour aur pure mahine ka kharcha, GST ke bina aur GST ke saath. Jaise AWS Mumbai c7i.xlarge ₹19.53/h aur Azure D4s v5 Spot ₹4.08/h, dono GST sahit. S3 storage aur internet egress ke INR rates bhi hain.

**Worked example, INR mein GST sahit (100 builds/day × 15 min):**

| Option | Kharcha / month |
|---|---|
| GitHub Actions, 4-core | ₹43,318 |
| Jenkins, AWS Mumbai, autoscaling agents | ₹24,722 |
| Jenkins, AWS Mumbai, spot agents | ₹14,877 |
| Jenkins, Azure Central India, spot agents | ₹12,361 |
| Local machine (sirf bijli) | ≈ ₹1,170 |

10× scale par GitHub Actions ₹4,33,180 aata hai, jabki Azure Central India spot ₹43,318.

**Ye baatein finance team se confirm karein:**
- Azure aur GitHub ke bill par 18% GST maine maan liya hai. Videshi vendor ke bill par GST aam taur par reverse charge se bharna padta hai.
- Company GST-registered hai to input tax credit mil sakta hai, jisse asli kharcha kam hoga.

GitHub ke figures mein Enterprise ka $300/month included hissa nahi ghataya gaya hai.

### USER 2026-12-15T04:39
मुझे यहाँ पे पूरी प्राइसिंग और सब कुछ उस हिसाब से चाहिए कि पूरा उस गिटहब के अभी करंट वर्कफ्लो से कितनी प्राइस डिक्रीज हो सकती है अगर हम सारे अभी न्यूक्लियस वाला प्रोजेक्ट जो ये है वो रेलवे पे डिप्लॉय हो चुका है। अगर जैंकिंग में एआई फेलियर रिजोल्यूशन वाला सेट करना है कि अगर कुछ फेल हो रहा है तो वो चेक करके ऑटो रिजॉल्व करके सारा पूरा ऑटोमेट वर्कफ्लो सेटअप करना है तो कितना कॉस्ट आएगा कि और एग्जिस्टिंग सिनेरियोज के कितनी कॉस्ट डिक्रीज होगी सारी चीज़ें चेक करनी है। अभी करंटली CI AWS पे सेट की हुई है तो मुझे पता है कि तुम्हें वो आइडिया नहीं होगा और अभी एक्सेस तो मुझसे ट्रैक नहीं कर सकते।

### CLAUDE 2026-12-15T04:43
Nucleus CI ka poora hisaab ek nayi file mein likh diya hai: `D:\local-ci\notes\nucleus-jenkins-ai-cost-plan.md`. Saare prices official pages se liye hain aur 14–15 Dec 2026 ko check kiye. Jenkins wali pichhli report se iska link bhi de diya hai.

**Baseline:** aapke current AWS CI ka data mere paas nahi hai. Isliye pichhli GitHub Actions report ke figures use kiye: ~2,500 runs/month aur ~$2,800 ka bill, jo GST sahit ≈ ₹3.06 lakh hai.

**Sirf CI ka kharcha, AI ke bina (per month, aaj ke $2,800 se tulna):**

| Option | Kharcha | Kami | ₹ GST sahit |
|---|---|---|---|
| GitHub Actions hi rakhein, runners AWS Mumbai spot par | $322 | 88% | ₹35,187 |
| Jenkins, AWS Mumbai spot agents | $399 | 86% | ₹43,655 |
| Jenkins, spot + CI optimisations | $248 | 91% | ₹27,156 |
| Jenkins, controller aur agents dono Railway par | $994 | 64% | ₹1,08,708 |
| Jenkins, office ke 3 local PCs | ~$40 (sirf bijli) | 99% | ₹4,376 |

Railway par CI agents ki salah nahi hai. DB tests ko Docker/Postgres containers chahiye, aur Railway ke pricing page par Docker-in-Docker ka koi zikr nahi mila. RAM ka bhi poora charge lagta hai. Jenkins ka controller (main server) wahan ~$20–25/month mein chal sakta hai.

**AI failure-resolution ka flow:**
1. Har failed build par AI pehchaanta hai ki failure flaky hai, infra ka hai ya code ka.
2. Flaky ya infra failure par build ek baar apne aap retry hota hai.
3. Code failure par AI fix likhta hai aur alag branch par commit karta hai, zyada se zyada 2 attempts.
4. Doosra model (A2A review) fix check karta hai. Uske signed verdict ke bina koi merge nahi hota.

**AI ka kharcha per month:**

| Setup | 5% builds fail hon | 15% builds fail hon |
|---|---|---|
| Haiku triage, Sonnet fix, Opus review (meri salah) | ~$192 (₹20,983) | ~$575 |
| Sab kuch Opus 5.5 | ~$370 | ~$1,109 |

Jenkins ka "Explain Error" plugin muft hai aur Claude support karta hai. Uska auto-fix feature abhi experimental hai.

**CI aur AI milakar:** Jenkins + spot agents + optimisations + AI ≈ **$440/month, yaani ~84% kam (≈ ₹48,111 GST sahit)**. Sab kuch Opus par chalayein aur failures zyada hon to kami ~46–78% rehti hai.

**Do zaroori baatein:**
- **Badi bachat GitHub-hosted runners hatane se aati hai, Jenkins se nahi.** GitHub Actions + AWS spot runners lagbhag utna hi sasta hai, aur usmein Jenkins ka migration aur dekhbhaal ka kaam nahi hai.
- **AI ka kharcha har CI system par lagbhag barabar hai.** Ye Jenkins ki wajah se nahi badhta ya ghatta.

**Ek baar ka kaam:** Jenkins migration 8–12 din, DB tests ke liye agent image 2–3 din, AI loop 5–8 din. Uske baad har mahine 4–8 ghante dekhbhaal.

**Assumptions:** in numbers mein ye maana gaya hai, aur pehle mahine ke asli data se inhein theek karna hoga:
- spot par 70% bachat
- optimisations se 50% kam kaam
- failure rate 5% / 15%
- har AI step ke token counts

Report ke section 0 mein likha hai ki AWS Cost Explorer se current CI ka kharcha kaise nikalein. Wo number milte hi baseline update ho jaayega.

### USER 2026-12-15T04:50
Numbers share karta hoon

### CLAUDE 2026-12-15T04:50
Theek hai. Ye numbers bhej dijiye. Jo pata ho wahi bhejein, baaki main assumption se bhar dunga:

1. **AWS Cost Explorer, pichhle 30 din:** Service = EC2 (aur EBS, NAT Gateway, Data Transfer agar alag dikhte hon), CI wale runners par filter karke. Total $ aur "Usage type" ke hisaab se breakdown.
2. **Runner setup:**
   - Kaun se instance type hain, jaise c7i.2xlarge
   - Kitne runners hain
   - Hamesha chalu rehte hain ya autoscale/spot hain
   - Kaunsa region hai (Mumbai ya US)
3. **GitHub billing:** Actions ka is mahine ka consumed aur billed amount, taaki pata chale ki ab bhi kitna GitHub-hosted par chal raha hai.
4. **Optional:**
   - Pichhle mahine CI ke kitne runs fail hue (failure rate)
   - Railway ka monthly usage bill, agar CI se juda kuch wahan bhi chalta hai

Screenshot ya copy-paste, dono chalega. Ho sake to account IDs aur instance IDs hata dein. Numbers milte hi report mein asli baseline daal kar saare scenarios aur bachat ke % dobara nikaal dunga.
