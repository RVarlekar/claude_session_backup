# ﻿You are the day shift of the NSE research lab. Follow lab/C

session `e00e5481-f352-426e-9884-bf47435b96ad` | 2026-12-09T03:31 -> 2026-12-09T03:34 (UTC) | 9 messages

### USER 2026-12-09T03:31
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

### CLAUDE 2026-12-09T03:31
I'm checking which commands this session is allowed to run. The runner calls are being blocked so far.

### CLAUDE 2026-12-09T03:31
Only the runner via Bash with that exact prefix is allowed, and DATABASE_URL is already set by the shift. Checking the options now.

### CLAUDE 2026-12-09T03:32
Open risk doesn't bind at 6 positions (6 × 1% = 6%), so E039 matches E038 exactly. I'll skip the 6/15 cell.

### CLAUDE 2026-12-09T03:32
More positions barely add trades (159 vs 150), so money, not position count, is the limit. Next I'm testing the 10% per-stock cap.

### CLAUDE 2026-12-09T03:33
Now the 0.5% risk arm.

### CLAUDE 2026-12-09T03:33
Running the last neighbour (stop 2.5, trail 5), then I'll write up the notes.

### CLAUDE 2026-12-09T03:34
Done running: 14 runs today (E038–E051). Now writing NOTES.md and the agenda.

### CLAUDE 2026-12-09T03:34
Today's shift is finished. I used 14 of the 40 allowed runs (E038–E051), all on the design period. None passed, so no blind check was used and nothing sealed was opened. Results are in `research/NOTES.md`, and the agenda is updated. Nothing was committed or pushed.

1. **Item 7 (more money invested):** 12-1 momentum makes +15% to +21% at every setting, with losses from the peak under 10%. But all of them are 14 to 20 points behind simply holding Nifty (+35%). The limit is cash and the 15% cap per share, not the number of positions.
2. **Item 8** was not run, because it only applied if item 7 beat Nifty. Items 5 and 6 are still blocked.
3. **Item 9 (holding winners longer)** is the best finding so far. A trailing stop of 5 × ATR made +31.3% with profit factor 2.0, only 3.7 points behind Nifty. The neighbouring setting (stop 2.5) also did well, so it does not look like one lucky setting.
4. **Number of tries:** 51 setting combinations tried in all, 0 pass today's rules, and the one blind check (E010) failed. The universe is today's Nifty 100 (companies that dropped out are missing), so results look better than reality. For momentum that bias could be bigger than the 3.7-point gap.
5. **Your decisions (in NOTES.md):**
   - Should we allow a code change so 12-1 can hold a trade longer than 40 days? It would be tested once, with settings fixed in advance. This is now proposed item 10 on the agenda.
   - Do you want E049 blind-checked even though it trails Nifty?
   - Can I add the pullback strategy?
