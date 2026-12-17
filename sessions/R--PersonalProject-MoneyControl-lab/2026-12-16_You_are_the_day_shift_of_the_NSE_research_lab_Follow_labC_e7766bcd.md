# ﻿You are the day shift of the NSE research lab. Follow lab/C

session `e7766bcd-f32b-4df6-8c45-baa8004573f2` | 2026-12-16T03:09 -> 2026-12-16T03:10 (UTC) | 4 messages

### USER 2026-12-16T03:09
﻿You are the day shift of the NSE research lab. Follow lab/CLAUDE.md exactly. It is now 08:39.
DATA: lab/nse.db (DATABASE_URL is already set to it). The stored candles end on 2026-12-15, the last finished trading day (today's candle is never stored while the market
is open). That is expected: work on it, and do not wait for, ask for or try to download today's data.
HARD TIME LIMIT: start no new lab/run.py run after 15:25 (one run takes about 4 minutes); at
15:45 this shift is stopped whether or not you are done, so write your notes before that.
1. Read research/AGENDA.md, research/NOTES.md and the last 30 rows of research/LOG.md.
2. Work the open agenda items from the top. Work them through lab/run.py only: design period first; a finished idea gets one
   blind check; unseal only what passed both, as the runner allows. At most 40 runs today. An item that needs a
   decision from the owner (a blind check of something that trails Nifty buy-and-hold, new strategy code, changing the
   pass rules) is not done: write the question in NOTES.md and go on with the next item.
3. Append today's note to research/NOTES.md (date, ids tried, what passed and failed, how many tries per pass, the
   survivorship caveat, what to try next) and tick or annotate the agenda items.
4. Do not commit, push, merge, start a server or touch anything outside this folder.
Finish with a 5-line summary in simple English.

### CLAUDE 2026-12-16T03:10
No owner answer has come in since 15 Dec, so both open agenda items are still blocked. I'm writing today's note and updating the agenda.

### CLAUDE 2026-12-16T03:10
Shell writes need approval, so I'll use the edit tools instead.

### CLAUDE 2026-12-16T03:10
1. No runs today: the only open agenda items are 5 (a new strategy, which needs your OK to write new code) and 6 (a wider universe, which is blocked). I found no answer from you since 14 Dec.
2. The lab total is unchanged: 53 ids tried, 0 pass the beat-Nifty rule, 1 blind check (it failed), 0 sealed periods opened. Every result looks better than reality because the universe is today's Nifty 100 and companies that dropped out are missing.
3. The data ends on 15 Dec (the last finished trading day), as expected. The Railway restore failed because its connection details have not been saved yet, so the shift used `lab/nse.db` instead. To fix this, run `.\scripts\restore_from_railway.ps1 -SaveSecrets` once.
4. I added today's note to `research/NOTES.md` with the same three questions for you, and marked 16 Dec on agenda items 5 and 6. This is the fourth idle shift in a row.
5. I made no commit or push and touched nothing outside this folder. To restart the work, answer one question: allow the pullback-to-20-day strategy, add a new agenda item, or pause the shift.
