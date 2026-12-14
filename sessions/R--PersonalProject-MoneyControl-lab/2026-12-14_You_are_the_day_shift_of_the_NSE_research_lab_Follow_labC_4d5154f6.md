# ﻿You are the day shift of the NSE research lab. Follow lab/C

session `4d5154f6-3de5-41de-b599-58decd9dfb5f` | 2026-12-14T03:30 -> 2026-12-14T03:31 (UTC) | 3 messages

### USER 2026-12-14T03:30
﻿You are the day shift of the NSE research lab. Follow lab/CLAUDE.md exactly. It is now 09:00.
DATA: the stored candles end on 2026-12-11, the last finished trading day (today's candle is never stored while the market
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

### CLAUDE 2026-12-14T03:31
Reading the agenda and the owner's plan files before deciding what to run.

### CLAUDE 2026-12-14T03:31
No backtests today: the agenda has nothing left that I can run without your yes.

1. The data ends on 2026-12-11, as expected. I made 0 runs today: no new ids, no blind check, no seal opened.
2. I ticked agenda item 10 as done. It was already tested on 11 Dec (E052): the 120-day hold made 2.8 points less than the 40-day version, so the 40 days stay.
3. Item 5 (a new strategy) needs your OK for new code, and item 6 (Nifty 200/500) is still blocked. I did not run more setting grids, because they would only add tries and not show anything real.
4. Lab total: 53 ids tried, 0 have beaten Nifty, 1 blind check (it failed). Every result is flattered because the list is today's Nifty 100, so companies that dropped out are missing.
5. Your call: OK the pullback strategy, give a new agenda item, or pause the day shift. The questions are in `research/NOTES.md`, and I only changed `NOTES.md` and `research/AGENDA.md`. Nothing is committed.
