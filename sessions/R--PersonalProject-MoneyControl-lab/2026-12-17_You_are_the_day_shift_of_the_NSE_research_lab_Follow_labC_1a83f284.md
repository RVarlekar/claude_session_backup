# ﻿You are the day shift of the NSE research lab. Follow lab/C

session `1a83f284-e8a6-40c9-8001-efae42aa4b56` | 2026-12-17T03:00 -> 2026-12-17T03:01 (UTC) | 4 messages

### USER 2026-12-17T03:00
﻿You are the day shift of the NSE research lab. Follow lab/CLAUDE.md exactly. It is now 08:30.
DATA: lab/nse.db (DATABASE_URL is already set to it). The stored candles end on unknown, the last finished trading day (today's candle is never stored while the market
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

### CLAUDE 2026-12-17T03:00
Using the Read tool instead.

### CLAUDE 2026-12-17T03:00
The shift's Python is missing — `R:\PersonalProject\MoneyControl` (the main project folder holding the `.venv`) no longer exists. Checking what is there before writing the note.

### CLAUDE 2026-12-17T03:01
I did no runs today. The lab's Python and git link both point to `R:\PersonalProject\MoneyControl`, and this session could not find that folder. Also, every open agenda item still needs your answer.

1. **Data:** the Railway restore and the price refresh both failed because Python could not be found. The shift log says the data ends on "unknown", so I can't give a date. If the 16 Dec refresh worked, `lab/nse.db` probably ends on 15 Dec, but I could not check that.
2. **Runs:** 0 runs, 0 new ids, no blind check and no sealed period opened. Agenda 5 (new strategy code) needs your yes. Agenda 6 (Nifty 200/500) is still blocked.
3. **Totals:** still 53 ids tried and 0 passed under the beat-Nifty rule. The only blind check (E010) failed. All results look better than they really are, because companies that left the Nifty 100 are missing from the data.
4. **Notes:** I added today's note to `research/NOTES.md` and marked items 5 and 6 in `research/AGENDA.md` with today's date. Nothing was committed, pushed or changed outside the lab folder.
5. **Your decisions:**
   - **Urgent:** put `R:\PersonalProject\MoneyControl` back, or set `MONEYCONTROL_PY` and run `git worktree repair` from the main repo. Until then, no shift can run anything.
   - Then answer the questions in NOTES.md: the pullback-to-20-day strategy, a new agenda item, or pause the shift. This is the fifth idle shift in a row.
