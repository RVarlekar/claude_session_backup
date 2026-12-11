# ﻿You are the day shift of the NSE research lab. Follow lab/C

session `21968c0a-8ccb-4017-b52c-e934ab29f7da` | 2026-12-11T03:31 -> 2026-12-11T03:33 (UTC) | 3 messages

### USER 2026-12-11T03:31
﻿You are the day shift of the NSE research lab. Follow lab/CLAUDE.md exactly. It is now 09:00.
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

### CLAUDE 2026-12-11T03:32
Every open agenda item is waiting on an owner decision, so no runs are allowed today. I'm writing the note now.

### CLAUDE 2026-12-11T03:33
I ran no experiments today: every open agenda item needs your decision before it can go ahead.

1. **No runs today.** No new ids, no blind check, no sealed period opened. Lab totals stay the same: 51 ids, 0 passes under the "must beat Nifty" rule, 1 blind check (E010, failed). As always, results flatter reality because the universe is today's Nifty 100 (survivorship).
2. **Why:** agenda 10 (longer time exit) and agenda 5 (new strategy) both need new code, which is your call. Agenda 6 (wider universe) is blocked because no idea has passed a blind check and the Nifty 200/500 data is not downloaded.
3. **What I chose not to run:** more trail/stop tests on 12-1 momentum or on high52. They are not on the agenda, and adding tries until one setting barely beats Nifty would be luck, not skill.
4. **My questions to you are in `research/NOTES.md`:** may the 12-1 time exit become 60 or 120 days? Should E049 get its one blind check? May I write the pullback strategy? Should the day shift pause until you add new items?
5. **Files changed:** I added today's note to `research/NOTES.md` and marked items 5, 6 and 10 in `research/AGENDA.md` as still waiting. Nothing is committed or pushed, and I didn't touch anything outside this folder. I tried to run the lab tests as a health check, but the command needed permission and I skipped it.
