"""One Packet, One Genius Upgrade -- make.fun entry builder.

Brief (official judge brief, in priority order):
1. One sentence, at most 180 characters, describing the single best
   upgrade for one packet of instant noodles and making the bowl sound
   mouth-watering; a sentence about anything else loses.
2. Make the bowl genuinely delicious to imagine: real flavor, texture,
   and aroma a chef would recognize, not vague praise.
3. A real, practical upgrade for an ordinary home cook: one or two
   cheap steps, not a full restaurant kitchen.
4. Concrete sensory detail, not abstraction.
5. Clear, correct English with no wasted words.
The upgrade must be a real ingredient or simple kitchen technique, not
a joke or an invented product. Length for its own sake is not judged.

Sixteen candidates (character counts measured exactly with Python len()):
 1. (143) Crack a six-minute egg over the steaming noodles so its jammy yolk melts into the broth, turning every slippery strand rich, golden, and silky.
 2. (141) Spoon chili crisp over the hot noodles so the crackling garlic and chile flakes bloom in oil, coating each strand with smoky heat and crunch.
 3. (130) Stir in brown butter until its toasted, nutty aroma rounds the salty broth and leaves the noodles glossy, warm, and deeply savory.
 4. (133) Whisk a spoon of white miso with soft butter into the broth for a creamy, fermented depth that makes the noodles taste slow-simmered.
 5. (120) Finish with toasted sesame oil and sliced scallions so nutty perfume and fresh green bite lift the rich, steaming broth.
 6. (124) Swirl in a spoon of peanut butter until the broth turns creamy and nutty, clinging to the noodles like a savory satay sauce.
 7. (129) Whisk Kewpie mayo with the seasoning packet and a ladle of hot broth into a silky sauce that coats the noodles in tangy richness.
 8. (126) Fold in chopped kimchi and a splash of its brine so the broth turns bright, garlicky, and spicy with a crunchy fermented bite.
 9. (129) Pour sizzling garlic oil over the noodles so crisp golden bits and toasted perfume make the plain broth taste freshly wok-tossed.
10. (126) Melt a slice of American cheese into the broth until it turns velvety and clings to every noodle like a salty, creamy blanket.
11. (116) Add lime juice and a dash of fish sauce to wake the broth with sour brightness and deep umami, like a quick tom yum.
12. (123) Simmer the noodles with a chopped ripe tomato until it collapses into a tangy, juicy broth that tastes fresh and sun-sweet.
13. (121) Soak dried shiitake in the cooking water, then slice them in for earthy, meaty chew and a broth with real mushroom depth.
14. (112) Crumble toasted nori over the bowl so its briny, roasted aroma and crisp flakes make each bite taste of the sea.
15. (118) Shower the noodles with fried shallots for sweet, caramelized crunch that contrasts the soft strands and savory broth.
16. (112) Temper an egg yolk with hot broth and stir it back in, creating a glossy, custardy sauce that hugs every noodle.

Internal pairwise tournament (single elimination; judged in brief order:
concrete flavor/texture/aroma, surprise, practicality, prompt fit;
generic entries lose):

Round of 16:
- #1 soft egg beats #16 egg-yolk emulsion: the jammy yolk melting over
  steaming strands is instantly visual and mouth-watering, while the
  tempered yolk, though clever, reads custardy and risks sounding like
  dessert rather than a savory bowl.
- #2 chili crisp beats #15 fried shallots: both give crunch, but chili
  crisp adds crackling garlic, blooming chile oil, smoky heat, and
  aroma in one spoon, where shallots only sweeten the top.
- #3 brown butter beats #14 nori: brown butter changes the whole broth
  with toasted, nutty aroma and gloss, while nori stays a briny garnish
  that wilts into the steam.
- #4 miso butter beats #13 shiitake: miso butter melts straight into a
  creamy, fermented, slow-simmered depth in seconds; shiitake needs
  soaking and slicing and gives chew more than transformation.
- #12 tomato beats #5 sesame-scallion: a collapsing ripe tomato turns
  the broth tangy, juicy, and sun-sweet, a real change of character;
  sesame oil and scallion merely perfume a bowl that stays itself.
- #6 peanut butter beats #11 lime-fish sauce: peanut butter makes the
  broth creamy and clinging like satay sauce on every strand, while
  lime and fish sauce brighten without adding body or texture.
- #7 Kewpie mayo beats #10 cheese: both are creamy, but the whisked
  Kewpie sauce is silky and tangy, cutting the salt, where melted
  cheese sits heavy and blanket-like and can turn gluey as it cools.
- #8 kimchi beats #9 garlic oil: kimchi brings bright acid, garlic,
  spice, and fermented crunch at once; garlic oil is fragrant but
  one-note and needs a pan and hot oil to make.

Quarter-finals:
- #2 chili crisp beats #1 soft egg: the egg adds richness only, while
  chili crisp layers crunch, heat, garlic, and fragrant oil over soft
  noodles, a bigger sensory contrast from one spoon.
- #4 miso butter beats #3 brown butter: brown butter is nutty and
  glossy, but miso adds fermented umami depth on top of creaminess,
  so the bowl tastes slow-simmered rather than merely buttered.
- #6 peanut butter beats #12 tomato: tomato is fresh and tangy, yet
  peanut butter coats and clings, turning thin broth into a sauce the
  noodles carry in every bite.
- #7 Kewpie mayo beats #8 kimchi: kimchi can hijack the bowl with acid
  and funk, while the Kewpie emulsion upgrades the packet's own
  seasoning into a silky sauce that still tastes like the noodles.

Semi-finals:
- #2 chili crisp beats #4 miso butter: miso butter is deep and creamy
  but soft on soft; chili crisp adds the missing crunch, chile heat,
  and crackling garlic aroma, so the bowl has contrast, not just body.
- #7 Kewpie mayo beats #6 peanut butter: peanut butter can turn sweet
  and cloying and fights some seasoning packets, while Kewpie's tang
  lifts the salt and its emulsion stays light, glossy, and savory.

Final:
- #7 Kewpie mayo beats #2 chili crisp: chili crisp is a superb topping,
  but it sits on the bowl; whisking Kewpie with the seasoning packet
  and hot broth transforms the broth itself into a silky, tangy sauce
  that coats every strand, which is the more genius single upgrade
  and the more mouth-watering transformation for one cheap spoon.

Revision stage 1 (fresh challenger pass / ingredient-and-technique
accuracy): the draft said "a ladle of hot broth" but never said how the
mayo avoids splitting or turning greasy, and it buried the payoff.
Rewritten to name the spoon measure, whisk until smooth off the heat
(the real technique: temper the mayo emulsion with hot broth instead
of boiling it), and end on glistening strands:
  (175) Off the heat, whisk a spoon of Kewpie mayo with the seasoning packet and hot broth until smooth, then toss the noodles through the silky, tangy sauce so every strand glistens.

Revision stage 2 (compression + read-aloud): stage 1 was accurate but
procedural; read aloud, "off the heat" and "until smooth" slowed the
sentence and "glistens" was a weaker payoff than a flavor image.
Compressed to the essential technique and closed on a concrete
comparison a chef recognizes -- rich tonkotsu -- so the final line
promises a transformed bowl, not just a shiny one:
  (162) Whisk a spoon of Kewpie mayo with the seasoning packet and hot broth, then toss in the noodles until the silky, tangy sauce coats every strand like rich tonkotsu.

Final entry: one sentence, 162 characters (limit 180), single upgrade
(one spoon of Kewpie mayo, whisked with the packet's own seasoning and
hot broth), concrete texture and flavor (silky, tangy, coats every
strand, rich tonkotsu), practical for any home cook.

REVISION 3 (post-check polish): re-read the final sentence against the
brief once more. Single-upgrade check: exactly one added ingredient --
a spoon of Kewpie mayo -- and the seasoning packet and hot broth it is
whisked with are already in the packet, so nothing extra is smuggled
in; the whisking is the emulsion technique that keeps the mayo silky
instead of greasy or split. Practicality: one spoon, one bowl, no pan,
no extra cooking, well under a minute for any home cook. Sensory
detail: "silky, tangy sauce coats every strand" gives texture, taste,
and coverage in one clause, and "like rich tonkotsu" lands the payoff
as a concrete bowl a judge can picture and crave. Alternatives were
considered (adding "off the heat" for technique precision, or swapping
"rich tonkotsu" for a gloss word), but each either slowed the sentence
or weakened the flavor image, so the sentence is retained verbatim at
162/180 characters, one sentence. The code below was hardened in this
revision: an explicit length assert and an explicit UTF-8 byte write
with no trailing newline.
"""

import os

ENTRY = "Whisk a spoon of Kewpie mayo with the seasoning packet and hot broth, then toss in the noodles until the silky, tangy sauce coats every strand like rich tonkotsu."

assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} outside 1..180"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
