# ﻿You are the day shift of the NSE research lab. Follow lab/C

session `3a1f5b61-cc54-4e43-b9ea-f5d04a74be91` | 2026-12-08T03:31 -> 2026-12-08T03:33 (UTC) | 7 messages

### USER 2026-12-08T03:31
﻿You are the day shift of the NSE research lab. Follow lab/CLAUDE.md exactly. It is now 09:01.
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

### CLAUDE 2026-12-08T03:31
Running the agenda 3 grid now. The shell won't take loops with variables, so each run gets its own command.

### CLAUDE 2026-12-08T03:31
Works. Continuing the grid.

### CLAUDE 2026-12-08T03:32
Agenda 4 so far: more risk raises return (best +16.6%) but still ~18 points behind Nifty. Checking whether the 25% position cap is what limits the 1% run.

### CLAUDE 2026-12-08T03:32
Cash-limited, no leverage, so testing a 50% position cap is meaningful. Two more runs.

### CLAUDE 2026-12-08T03:33
The E027 gain doesn't hold on its neighbours (+5.6% fail, +7.0% pass), so it looks like a lucky point. I'll stop running here. Items 5 and 6 and any blind check need the owner. Writing notes now.

### CLAUDE 2026-12-08T03:33
I ran 16 tests today (E017 to E032), all on the design period. 12 passed and none needs a blind check yet, because they all earn less than simply holding Nifty 50.

1. **Selectivity (agenda 3):** I tested 8 new combinations of minimum score and number of positions (E017 to E024). 7 passed. Holding 4 positions at the default score of 75 is still the best point, and lowering the score to 65 lets in weak trades.
2. **Risk per trade (agenda 4):** I tested 8 sizes (E025 to E032) and 5 passed. More risk helps only if the total open-risk limit is raised with it. The best run made +16.6% with a 10.6% drawdown, but Nifty made +35% in the same 3 years.
3. **Warning:** the +15% from E027 (0.5% risk a trade) fell to +5.6% and +7.0% when I changed the stop and trailing settings slightly, so it looks partly lucky. In total the lab has tried 32 ideas for 17 design passes. The stock list is today's Nifty 100 (companies that dropped out are missing), so all results look better than they really were.
4. **I need your decision** on four questions, written in `research/NOTES.md`: whether to spend one blind check even though everything trails Nifty (I suggest the E010 settings), whether passing should require beating Nifty, whether I may add code for a new strategy (agenda 5), and agenda 6, which is blocked because no idea has passed a blind check and the Nifty 200/500 prices aren't downloaded.
5. The notes and the agenda ticks are written. Nothing is committed or pushed, and nothing outside this folder was touched.
