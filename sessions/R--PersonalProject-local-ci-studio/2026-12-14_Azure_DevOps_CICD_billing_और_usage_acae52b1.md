# Azure DevOps CI/CD billing और usage

session `acae52b1-a550-40e8-a08c-6565173cf79c` | 2026-12-14T10:54 -> 2026-12-14T11:36 (UTC) | 6 messages

### USER 2026-12-14T10:54
Background (from the session that started this one):
The user earlier had a cost study done for their office's enterprise GitHub Actions bill (report kept at `D:\local-ci\notes\github-actions-cost-report.md`) and is now comparing other CI/CD systems. This is office research: never write it inside `R:\PersonalProject\...` (those folders are auto-pushed to PUBLIC GitHub repos) and do not edit or commit anything in the current folder `R:\PersonalProject\local-ci-studio`. Do not name any of the user's private projects. Do not publish a claude.ai artifact unless the user asks; keep it as a local file. The user reads Hindi (Devanagari) with English technical terms. No real billing account access is available: use public documentation only, and do not sign in anywhere.

Task:
Research and write a report on Azure DevOps CI/CD (Azure Pipelines) billing and usage, for an enterprise team that wants to cut its CI/CD bill.

Cover:
- How Azure Pipelines is billed today: Microsoft-hosted parallel jobs, self-hosted parallel jobs, free grants (public/private projects), minutes limits, Basic/Test Plans user licences, Artifacts storage, and how billing goes through an Azure subscription.
- Where usage can be seen: Organization settings → Billing / Parallel jobs, pipeline analytics, Azure Cost Management, the REST APIs that return usage and parallel-job consumption.
- The main cost drivers and concrete ways to cut them: self-hosted agents (incl. on a local PC / VM scale-set agents), caching, path filters, PR-only triggers, cancelling superseded runs, test splitting, fewer parallel jobs, retention.
- A short comparison with GitHub Actions billing and with running CI on a local machine.
- Use current, official Microsoft pricing pages and docs; give each price with its source link and the date you checked it. Say clearly where a price varies by region or plan.

Deliverable: a Markdown report `azure-devops-cicd-billing.md` in `D:\local-ci\notes\` (create the folder if missing), written in Hindi with English technical terms, plus a short summary in your final message. Done = report saved, every price sourced and dated.

Shared notes folder for this group of sessions (outside the repo; read siblings' notes there, leave hand-over notes or large findings there instead of pasting them into messages): C:\Users\Developerpc-Rahul\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_df049a15-6d2b-4f2d-995c-4ef090be0971

### CLAUDE 2026-12-14T10:58
Report लिख दी है; अब shared notes में एक छोटा hand-over note छोड़ रहा हूँ और काम समेट रहा हूँ।

### CLAUDE 2026-12-14T10:59
I saved the report as `D:\local-ci\notes\azure-devops-cicd-billing.md`. It is in Hindi with English technical terms. Every price has its official Microsoft link and the date I checked it (14 Dec 2026). I also left a short hand-over note in the shared notes folder. Nothing in `R:\PersonalProject\local-ci-studio` was edited or committed.

**Summary:**
- **How it's billed:** Azure Pipelines charges for how many jobs can run at the same time ("parallel jobs"), not for minutes.
  - A Microsoft-hosted parallel job costs **$40/month** with no minute limit, up to 360 minutes per job.
  - A self-hosted parallel job costs **$15/month**.
  - You get one of each free. The free hosted one is capped at 1,800 minutes a month and 60 minutes per run.
  - Each Visual Studio Enterprise subscriber in the organization adds one more free self-hosted job.
- **Licences:**
  - Basic: **$6 per user per month**, first 5 users free.
  - Basic + Test Plans: **$52 per user per month**.
  - Stakeholder access is free.
- **Artifacts storage:** 2 GiB free, then $2, $1, $0.50 and $0.25 per GiB as usage grows.
- **Billing path:** every charge goes on the monthly bill of the linked Azure subscription.
- **Region and plan:** prices are set in USD and converted at the London spot rate. Enterprise Agreement and CSP contracts may have their own prices. The VM cost of self-hosted Azure pools (VM scale sets, Managed DevOps Pools) depends on region and VM size.
- **Public projects are retired:** you can't create new ones, and existing ones turn private in 2027.
- **Where to see usage:**
  - Organization settings → Parallel jobs → "View in-progress jobs".
  - Organization settings → Billing.
  - The agent pool's Pool consumption report, covering the last 30 days.
  - Each pipeline's Analytics tab.
  - The Analytics OData feed.
  - The Builds – List REST API.
  - Azure Cost Management.
- **Biggest savings:**
  - Self-hosted agents, $15 instead of $40 per job, or nearly free with VS Enterprise subscribers.
  - Buying only as many parallel jobs as the consumption report shows you use.
  - Running fewer jobs: path filters, CI trigger off with PR validation only, batching commits, cancelling superseded runs, skipping draft PRs, and caching.
  - Moving read-only users to free Stakeholder access.
  - Retention policies for stored runs and packages.
- **Rough comparison:** GitHub charges per minute and does not charge for self-hosted runners. Azure charges a flat amount per parallel job, so heavy CI is often cheaper there. If you need about 10 jobs at once, that is roughly $360/month on hosted agents or $135/month self-hosted, plus your own machines. This is an estimate, not a quote. A local PC has no bill at all, but it can only run a few jobs at once.

**What I couldn't confirm** (listed at the end of the report):
- The per-minute rate for GitHub-hosted agents inside Azure Pipelines.
- A documented REST API that returns parallel-job usage.
- The default number of days pipeline runs are kept.
- Whether a new push to an Azure Repos PR automatically cancels the PR's in-progress check run.
- Actual Enterprise Agreement and CSP contract prices.

### USER 2026-12-14T11:34
GitHub-hosted PAYG agents का per-minute rate भी check करो

### CLAUDE 2026-12-14T11:35
Public Retail Prices API से rates मैंने खुद भी verify कर लिए। अब report update कर रहा हूँ।

### CLAUDE 2026-12-14T11:36
मैंने GitHub-hosted agents (PAYG) के per-minute rates check करके report में section **1.1a** जोड़ दिया है: `D:\local-ci\notes\azure-devops-cicd-billing.md`. Official pricing page पर इन machines का rate सिर्फ़ **"$-/min"** दिखता है, number नहीं। इसलिए मैंने rates Microsoft के public **Azure Retail Prices API** (`prices.azure.com`) से लिए और खुद query करके जाँचे (14 Dec 2026)। सभी rates USD में और Global हैं, यानी region के हिसाब से नहीं बदलते।

| Machine | USD/min | Effective from |
|---|---|---|
| Linux 8-core (32 GB RAM) | **$0.022** | 1 May 2026 |
| Linux 16-core (64 GB RAM) | **$0.042** | 1 May 2026 |
| Windows 8-core | **$0.042** | 1 May 2026 |
| Windows 16-core | **$0.082** | 1 May 2026 |
| macOS Standard (M1) | **$0.062** | 1 May 2026 |
| macOS XL (M2) | **$0.102** | 1 May 2026 |
| Linux ARM64 2 / 4 / 8 / 16-core | $0.005 / $0.008 / $0.014 / $0.026 | 1 Dec 2026 |
| Windows arm64 2 / 4 / 8 / 16-core | $0.008 / $0.014 / $0.026 / $0.050 | 1 Dec 2026 |

ध्यान देने वाली बातें:
- **कोई free minutes नहीं हैं।** हर minute का पैसा लगता है, पर इसके लिए parallel job ख़रीदना ज़रूरी नहीं।
- **2-core x64 Linux का कोई per-minute rate नहीं है।** छोटे x64 jobs के लिए $40/month वाला Microsoft-hosted parallel job ही रास्ता है।
- **Mapping नाम से की है:** API इन rates को "GitHub-hosted" नहीं कहता, बस "Azure Pipelines … Job" कहता है। मैंने इन्हें pricing page की GitHub-hosted list से नाम मिलाकर जोड़ा है।
- **ARM64 वाले sizes unconfirmed हैं:** ये न pricing page पर हैं, न Learn page पर। GitHub-hosted pool में मिलते हैं या नहीं, पता नहीं।
- **Minute की rounding:** हर job ऊपर के पूरे minute तक गिना जाता है या per-second, यह docs में नहीं लिखा।
- **Location:** macOS agents org कहीं भी हो, हमेशा US में चलते हैं।
- **Contract prices:** ये retail list prices हैं; EA/CSP agreement में असली कीमत अलग हो सकती है।

Section 5 की GitHub Actions से तुलना वाली table में भी ये rates जोड़ दिए हैं। macOS दोनों जगह $0.062/min है।
