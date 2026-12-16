# Save the Oversalted Soup

[![make.fun · u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
[![rank](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/yeshen18260843523-arch/makefun-oversalted-soup/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
[![reward](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/yeshen18260843523-arch/makefun-oversalted-soup/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)

A small Python program that writes a practical rescue plan for a pot of
vegetable soup that came out far too salty, with guests arriving in twenty
minutes and only ordinary kitchen staples on hand.

The plan is built around three honest levers. First, some of the salty broth
is ladled out and reserved as future seasoning stock, so the fix wastes
nothing instead of pouring flavor down the sink. Second, measured hot
unsalted liquid plus unsalted rice or pasta and frozen vegetables increase
the volume that the same amount of salt is spread through, which genuinely
lowers the salt in every spoonful. Third, a little fat, sugar, and lemon
juice rebalance how the remaining saltiness is perceived. There is no claim
that anything magically absorbs salt out of the pot.

## Running it

```bash
python3 main.py
```

The program validates the entry before writing it: at most 120 words, five
numbered steps with real amounts and times, a single closing line explaining
why the fix works, and no links or brand names. It writes the entry to
`/output/entry.txt`, falling back to `./entry.txt` when `/output` is not
writable.

Contest page: https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e
