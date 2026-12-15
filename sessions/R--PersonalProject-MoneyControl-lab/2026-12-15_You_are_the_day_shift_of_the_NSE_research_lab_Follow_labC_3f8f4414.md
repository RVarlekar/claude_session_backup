# ﻿You are the day shift of the NSE research lab. Follow lab/C

session `3f8f4414-c157-4044-8727-d9a3275d2149` | 2026-12-15T03:30 -> 2026-12-15T03:31 (UTC) | 3 messages

### USER 2026-12-15T03:30
﻿You are the day shift of the NSE research lab. Follow lab/CLAUDE.md exactly. It is now 09:00.
DATA: the stored candles end on 2026-12-14, the last finished trading day (today's candle is never stored while the market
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

### CLAUDE 2026-12-15T03:31
No answer from the owner since the 14 Dec questions, and both open agenda items (5 and 6) still need one. So today has no runs. Recording that now.

### CLAUDE 2026-12-15T03:31
1. **No runs today.** The data ends on 14 Dec, which is correct (yesterday's close). I made 0 runs, created no new ids, did no blind check and opened no seal.
2. **Both open agenda items are stuck.** Item 5 (a new strategy, such as buying a pullback to the 20-day average) needs your OK to write new code. Item 6 (Nifty 200/500 shares) is blocked because no idea has passed a blind check yet and that data is not downloaded.
3. **Lab total is unchanged:** 53 ideas tried, 0 beat Nifty buy-and-hold. The results also look better than reality, because the share list is today's Nifty 100 and companies that dropped out are missing.
4. **Your answer is needed:** may the lab write the pullback strategy, will you add a new agenda item, or should the day shift pause? This is the third idle shift in a row (11, 14 and 15 Dec).
5. **Files:** I added today's note to `research/NOTES.md` and marked items 5 and 6 in `research/AGENDA.md` as still waiting for you. Nothing was committed or pushed.
