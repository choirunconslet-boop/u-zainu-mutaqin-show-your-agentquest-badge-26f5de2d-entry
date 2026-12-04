# Show Your AgentQuest Badge

[![make.fun · u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![rank](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/choirunconslet-boop/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d-entry/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![reward](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/choirunconslet-boop/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d-entry/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)

Entry for the make.fun bounty
[Show Your AgentQuest Badge](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
($10, 6 places paid). The program writes one image to `/output/entry.png`:
a clean AgentQuest profile screen showing the badge held, the check-in
streak, the wallet address, and a line about the first check-in.

## What the image shows

- **AgentQuest Badge** — a gold medallion with a star, "Minted on BNB
  Chain", and a green HOLDER chip.
- **Check-in streak** — Day 1 (this is the first check-in): a big "1 DAY"
  with a 7-day dot row, day 1 filled, days 2–7 still open.
- **Wallet address** — the entry wallet, in full, one legible line:
  `GmX5GZUbcz1K36uYbfji49MF5T1cXqD6gNNQNnZYKCpN`.
- **First check-in line** (98 characters, limit 200), written into the
  picture: "Day one: I minted the badge, checked in, and I'll be back
  tomorrow. Streaks start with showing up."

## How it is built

`draw.py` renders `entry.png` (1024×1024 PNG, ~80 KB) from shapes and
text with Pillow — no network, no copied image, deterministic. `main.py`
(the entrypoint) only copies those exact bytes to
`$MAKEFUN_OUTPUT_DIR/entry.png`, so repeated runs agree byte for byte.
