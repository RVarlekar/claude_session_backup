# ﻿You are the day shift of the NSE research lab. Follow lab/C

session `e79125db-000d-4dfe-a4db-da2b0a162ab6` | 2026-12-18T03:00 -> 2026-12-18T03:00 (UTC) | 4 messages

### USER 2026-12-18T03:00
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

### CLAUDE 2026-12-18T03:00
Same situation as yesterday so far: both open agenda items wait for the owner, and the shift's refresh failed. Checking whether the project's Python is back.

### CLAUDE 2026-12-18T03:00
The project folder `R:\PersonalProject\MoneyControl` is still missing, so `lab/run.py` cannot run, and there is still no owner answer. Writing today's note and annotating the agenda.

### CLAUDE 2026-12-18T03:00
I ran no tests today (0 of the 40 allowed): no new ids, no blind check, no sealed period opened.

1. **The project folder is still missing.** `R:\PersonalProject\MoneyControl` does not exist. That is where the lab's Python lives, so `lab/run.py`, the price refresh and the Railway restore cannot run. The shift log says the data "ends on unknown", and I did not read any result today.
2. **No open item could run even with Python.** Agenda 5 (a new strategy) needs your yes for new code. Agenda 6 (Nifty 200/500) is still blocked: nothing has passed a blind check, and that data is not downloaded.
3. **Lab total is unchanged:** 53 tests tried, 0 beat Nifty, 1 blind check (E010, failed), 0 sealed. The usual warning applies: the universe is today's Nifty 100, so companies that dropped out are missing and every result looks better than it really is.
4. **Your questions are in `research/NOTES.md`:** (0, urgent for the second day) bring the folder back, or set `MONEYCONTROL_PY` and run `git worktree repair`; (1) may I write the pullback-to-20-day strategy; (2) or add a new agenda item; (3) or pause the shift. This is the sixth idle shift in a row.
5. **Files changed:** today's note in `research/NOTES.md`, and the dates of items 5 and 6 in `research/AGENDA.md`. No commit, push, merge or server.
