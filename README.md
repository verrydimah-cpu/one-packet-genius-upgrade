[![make.fun · u-bryanphan-one-packet-one-genius-upgrade-2ed9c040](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/verrydimah-cpu/one-packet-genius-upgrade/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/verrydimah-cpu/one-packet-genius-upgrade/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)

# One Packet, One Genius Upgrade

> Whisk a spoon of Kewpie mayo with the seasoning packet and hot broth, then toss in the noodles until the silky, tangy sauce coats every strand like rich tonkotsu.

One sentence, 162 characters (limit 180): a single practical upgrade —
one spoon of Kewpie mayo whisked with the packet's own seasoning and
hot broth — that turns thin instant-noodle broth into a silky, tangy
sauce coating every strand.

## Run

```sh
python3 -P -s main.py
```

Writes the entry sentence to `/output/entry.txt` (UTF-8, no trailing
newline).

## How it was chosen

Sixteen candidate upgrades (soft egg, chili crisp, brown butter, miso
butter, sesame-scallion, peanut butter, Kewpie mayo, kimchi, garlic
oil, cheese, lime-fish sauce, tomato, shiitake, nori, fried shallots,
egg-yolk emulsion) were written as single sentences under 180
characters and run through a pairwise single-elimination tournament
judged on concrete flavor/texture/aroma, surprise, practicality, and
prompt fit. Kewpie mayo beat chili crisp in the final: chili crisp is
a superb topping, but it sits on the bowl, while the whisked Kewpie
emulsion transforms the broth itself into a sauce. The winner then
went through two revision stages — first for technique accuracy
(tempering the mayo with hot broth so it stays smooth instead of
splitting), then a compression and read-aloud pass that closed the
sentence on a concrete flavor image, rich tonkotsu. The full
candidates, character counts, tournament, and revisions are recorded
in the `main.py` docstring.

Revision 3 (post-check polish) re-reviewed the sentence for the single
Kewpie-emulsion upgrade, practicality, and sensory detail, and retained
it verbatim at 162/180 characters; the writer code was hardened with an
explicit length assert and an explicit UTF-8 byte write.

## License

MIT — see [LICENSE](LICENSE).
