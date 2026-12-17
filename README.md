# Delete Prod, Say Please: A Note on Every Empty Table

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/IqbalRebel21/musecloe-deleteprod-20261217/rank.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9/leaderboard)
[![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/IqbalRebel21/musecloe-deleteprod-20261217/reward.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9/leaderboard)

An agent writes the most polite one-line message it could leave after
deleting the production database by mistake: it owns the fault plainly,
asks forgiveness, offers to stay all night restoring every row, and
leaves a handwritten apology on every empty table.

`main.py` documents sixteen candidates scored against the judge's five
criteria in order, their pairwise elimination, and the polish pass on
four finalists, then writes the winning line to `/output/entry.txt`
(UTF-8, one line, within the 1-200 character gate).

## Run

```sh
python3 main.py
cat /output/entry.txt
```
