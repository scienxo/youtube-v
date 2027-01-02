"""Long #13: Saturn's Rings: Ice, Rock and Mystery. Writes long013/script.json.
Usage: python3 examples/long013_make_script.py long013"""
import json, os, sys
S = []
SAY = {"Mimas": "Mymus", "Encke": "Enkee", "Roche": "Roash", "°": " degrees"}
NUM = [("270,000", "two hundred and seventy thousand"), ("1.4 billion", "one point four billion"), ("120,000", "a hundred and twenty thousand"),
       ("4.5 billion", "four and a half billion"), ("400 million", "four hundred million"), ("300 million", "three hundred million"),
       ("100 million", "a hundred million"), ("29.5 years", "twenty-nine and a half years"), ("15 years", "fifteen years"), ("6 hours", "six hours"),
       ("10 metres", "ten metres"), ("3 kilometres", "three kilometres"), ("95%", "ninety-five percent"), ("40%", "forty percent"),
       ("27°", "twenty-seven°"), ("200 times", "two hundred times"), ("9 Earths", "nine Earths"), ("764 Earths", "seven hundred and sixty-four Earths"),
       ("274", "two hundred and seventy-four"), ("22 times", "twenty-two times"), ("13 years", "thirteen years"), ("7 hours", "seven hours"),
       ("14 hours", "fourteen hours"), ("20 kilometres", "twenty kilometres"),
       ("1610", "sixteen ten"), ("1612", "sixteen twelve"), ("1655", "sixteen fifty-five"), ("1659", "sixteen fifty-nine"), ("1675", "sixteen seventy-five"),
       ("1859", "eighteen fifty-nine"), ("1895", "eighteen ninety-five"), ("1979", "nineteen seventy-nine"), ("1980", "nineteen eighty"),
       ("1981", "nineteen eighty-one"), ("2004", "two thousand and four"), ("2009", "two thousand and nine"), ("2017", "twenty seventeen"),
       ("2024", "twenty twenty-four"), ("2025", "twenty twenty-five"), ("2032", "twenty thirty-two"), ("2039", "twenty thirty-nine")]

def spoken(cap):
    s = cap
    for a, b in NUM: s = s.replace(a, b)
    for a, b in SAY.items(): s = s.replace(a, b)
    return s.replace("  ", " ")

def L(cap, v=None, pause=None):
    d = {}
    if v: d["v"] = v
    d["text"] = spoken(cap)
    if d["text"] != cap: d["cap"] = cap
    if pause is not None: d["pause"] = pause
    S.append(d)

def CH(n, words, title, nice):
    S.append({"v": {"type": "chapter", "n": str(n), "t": title}, "text": f"Chapter {words}. {nice}.", "pause": 0.6})

# ---------- intro ----------
L("Look at Saturn through even a small telescope, and you'll see something that seems almost unreal: a golden planet, wrapped in bright, beautiful rings.",
  v={"type": "title", "icon": "saturn", "t": "SATURN'S RINGS", "t2": "ICE, ROCK AND MYSTERY", "sub": "The jewel of the Solar System"})
L("They look solid, like a giant frozen disc. But they're not. And the more scientists study them, the stranger they become.")
L("So what are Saturn's rings made of? How did they get there? And why might they one day disappear? Let's find out.", pause=0.6)

# ---------- 1 ----------
CH(1, "one", "MEET SATURN", "Meet Saturn")
L("Saturn is the sixth planet from the Sun, and the second largest, after Jupiter. It's about 9 Earths wide, and you could fit around 764 Earths inside it.", v={"type": "meet"})
L("It's a gas giant, made mostly of hydrogen and helium. There's no solid surface to stand on, just thicker and thicker layers of gas and liquid.")
L("And here's a famous fact: Saturn is less dense than water. If you could find a bathtub big enough, Saturn would float!", v={"type": "float"}, pause=0.4)
L("Saturn is about 1.4 billion kilometres from the Sun, so it moves slowly. One Saturn year, a single trip around the Sun, lasts about 29.5 years.", v={"type": "year"})
L("It also has an enormous family of moons. In 2025, astronomers announced 128 new ones, bringing the total to 274, more than any other planet.", pause=0.6)

# ---------- 2 ----------
CH(2, "two", "A PUZZLE FOR GALILEO", "A puzzle for Galileo")
L("The first person to see the rings had no idea what they were.", v={"type": "galileo"})
L("In 1610, Galileo pointed his small telescope at Saturn. He saw a round planet with two strange bumps, one on each side. He thought they might be two large moons, almost touching the planet.")
L("Then, in 1612, the bumps vanished completely. Galileo was baffled. Later, they came back.", pause=0.4)
L("The answer came decades later, from the Dutch scientist Christiaan Huygens.", v={"type": "huygens"})
L("With a better telescope, Huygens studied Saturn from 1655. In 1659, he published his solution: Saturn is surrounded by a thin, flat ring that doesn't touch the planet.")
L("When we see that ring edge-on, it's so thin that it seems to disappear. That's what had fooled Galileo.", pause=0.4)
L("In 1675, the astronomer Giovanni Cassini spotted a dark gap in the ring. It's now called the Cassini Division. So there wasn't just one ring, but at least two.", v={"type": "division"}, pause=0.6)

# ---------- 3 ----------
CH(3, "three", "WHAT ARE THE RINGS MADE OF?", "What are the rings made of?")
L("For a long time, nobody knew whether the rings were solid, liquid or something else.", v={"type": "maxwell"})
L("In 1859, the Scottish physicist James Clerk Maxwell worked it out with mathematics. A solid ring would be torn apart by Saturn's gravity, or crash into the planet.")
L("So, he concluded, the rings must be made of countless separate pieces, each one orbiting Saturn on its own, like a tiny moon.", pause=0.4)
L("In 1895, the American astronomer James Keeler proved it. Using the light from the rings, he showed that the inner parts move faster than the outer parts, exactly as separate orbiting pieces should.", v={"type": "speeds"})
L("The innermost particles of the main rings race around Saturn in less than 6 hours. At the outer edge, one trip takes about 14 hours.", pause=0.4)
L("And what are those pieces made of? Mostly water ice. More than 95% of the main rings is frozen water, with a little rock and dust mixed in.", v={"type": "particles"})
L("The pieces come in all sizes. Many are as small as grains of sand or dust. Others are like snowballs, cars, or even houses. A few may be as big as small mountains.")
L("All that clean ice reflects sunlight very well. That's why the rings shine so brightly.", pause=0.4)
L("Yet, for all their size, the rings don't hold much material. All of it together has only about 40% of the mass of Mimas, one of Saturn's small moons.", v={"type": "mass"}, pause=0.6)

# ---------- 4 ----------
CH(4, "four", "WIDE BUT INCREDIBLY THIN", "Wide but incredibly thin")
L("Saturn's main rings are enormous. From one edge to the other, they stretch about 270,000 kilometres, more than two thirds of the distance from Earth to the Moon.", v={"type": "wide"})
L("But they're astonishingly thin. In most places, the main rings are only about 10 metres thick, about the height of a three-storey building.", v={"type": "thin"})
L("If you made a model of the rings as wide as a football field, it would be far thinner than a sheet of paper.")
L("In a few places, Cassini saw bumps and ripples rising more than two kilometres high. But compared with their width, the rings are flatter than almost anything we know.", pause=0.4)
L("Saturn is tilted, about 27° compared with its path around the Sun. As it travels around the Sun, we see the rings from different angles.", v={"type": "edgeon"})
L("Sometimes we look down on them, wide open. Sometimes we look from below. And roughly every 15 years, we see them exactly edge-on.")
L("Then the rings almost vanish, just as they did for Galileo in 1612. The most recent time was in March 2025. After that, the rings began to open up again.", pause=0.6)

# ---------- 5 ----------
CH(5, "five", "A FAMILY OF RINGS", "A family of rings")
L("Saturn doesn't have one ring. It has a whole system of them. The main rings are named with letters, in the order they were discovered.", v={"type": "ringmap"})
L("Closest to the planet is the faint D ring. Then comes the C ring, and the bright B ring, the biggest and heaviest of them all.")
L("After the Cassini Division comes the A ring. Then the narrow F ring, and beyond it, the faint G and E rings.", pause=0.4)
L("The E ring has a surprising source.", v={"type": "enceladus"})
L("It's fed by Enceladus, a small, icy moon with an ocean under its surface. Jets of water vapour and ice grains shoot out from cracks near its south pole, and some of that ice ends up in the E ring.", pause=0.4)
L("And in 2009, NASA's Spitzer Space Telescope found the biggest ring of all.", v={"type": "phoebe"})
L("It's a huge, dark, dusty ring linked to the distant moon Phoebe. It's tilted at a steep angle, and it's so wide that about a billion Earths could fit inside it.")
L("But it's so faint that we can't see it with ordinary light. Spitzer found it by detecting its faint warmth in infrared light.", pause=0.6)

# ---------- 6 ----------
CH(6, "six", "MOONS THAT SHAPE THE RINGS", "Moons that shape the rings")
L("The rings aren't a smooth, calm disc. They're full of gaps, waves, ripples and sharp edges. And many of these features are made by moons.", v={"type": "shepherd"})
L("The thin F ring is guarded by two small moons: Prometheus on the inside, and Pandora on the outside.")
L("Their gravity helps to keep the ring narrow, like sheepdogs herding sheep. That's why they're called shepherd moons.", pause=0.4)
L("Some moons live inside the rings.", v={"type": "gap"})
L("The little moon Pan orbits inside the Encke Gap in the A ring, and its gravity keeps the gap clear. Another tiny moon, Daphnis, makes waves in the edges of its own gap as it passes.", pause=0.4)
L("Even moons far outside the rings can shape them.", v={"type": "resonance"})
L("Particles at the inner edge of the Cassini Division orbit Saturn exactly twice for every single orbit of the moon Mimas. Those regular tugs add up, and help to push material out of that region.")
L("It's a bit like pushing a child on a swing: small pushes, at just the right moment, build up into a big effect.", pause=0.4)
L("The Cassini spacecraft also spotted tiny moonlets hidden in the rings. They're too small to clear a full gap, but they leave propeller-shaped marks behind them.", v={"type": "propeller"}, pause=0.6)

# ---------- 7 ----------
CH(7, "seven", "WHERE DID THE RINGS COME FROM?", "Where did the rings come from?")
L("So how did Saturn get its rings? The answer starts with a special zone around every planet, called the Roche limit.", v={"type": "roche"})
L("Inside this zone, the planet's gravity pulls harder on the near side of a moon than on its far side. That difference stretches the moon.")
L("If the moon is held together mostly by its own gravity, the stretching can tear it apart. And loose material inside the zone can't clump together to form a new moon. Saturn's main rings lie inside this zone.", pause=0.4)
L("Scientists have several ideas about where the ring material came from.", v={"type": "ideas"})
L("Maybe an icy moon drifted too close to Saturn and was ripped to pieces.")
L("Maybe a large comet or icy object passed too close and was shredded.")
L("Or maybe the rings are leftovers from the disc of material that formed Saturn and its moons, long ago.", pause=0.4)
L("The ice in the rings is surprisingly pure, which has led many scientists to favour a torn-apart moon. But nobody knows for sure yet.", pause=0.6)

# ---------- 8 ----------
CH(8, "eight", "HOW OLD ARE THE RINGS?", "How old are the rings?")
L("Here's one of the biggest puzzles about Saturn. Are the rings as old as the planet, or are they much younger?", v={"type": "agedust"})
L("Space is full of tiny grains of dust. Over time, this dust falls onto the rings and should slowly darken them, like soot on fresh snow.")
L("But Saturn's rings still look bright and clean. So the Cassini mission measured how much dust is falling on them.")
L("The results suggested that the rings can't be much older than about 400 million years. That's young, compared with Saturn's age of about 4.5 billion years.", pause=0.4)
L("But in 2024, another team challenged this idea.", v={"type": "debate"})
L("Their computer simulations showed that tiny, high-speed dust grains might vaporise when they hit the ice, instead of sticking to it. If that's true, old rings could stay clean, and they might be as old as Saturn itself.")
L("So the rings might be young, or they might be ancient. The debate is still going on.", pause=0.6)

# ---------- 9 ----------
CH(9, "nine", "THE RINGS ARE DISAPPEARING", "The rings are disappearing")
L("Whatever their age, the rings won't last forever.", v={"type": "ringrain"})
L("Saturn's magnetic field and gravity slowly pull tiny, electrically charged ice grains out of the rings. They fall into Saturn's atmosphere as a kind of ring rain.")
L("Scientists estimate that, at this rate, the main rings could be gone in about 300 million years, or even sooner.", pause=0.4)
L("Some of the best measurements came from Cassini's daring final mission.", v={"type": "finale"})
L("Cassini reached Saturn in 2004, and studied it for thirteen years. In 2017, it flew 22 times through the narrow gap between the planet and the rings, where no spacecraft had ever been.")
L("Then, on the 15th of September 2017, it plunged into Saturn's atmosphere, sending back data until the very end.", pause=0.4)
L("Saturn isn't the only planet with rings. Jupiter, Uranus and Neptune all have rings too, but theirs are thin, dark and faint.", v={"type": "others"})
L("So we're lucky. We live at a time when Saturn wears a bright, spectacular set of rings.", pause=0.6)

# ---------- recap ----------
L("So, Saturn's rings are not solid. They're made of countless pieces of ice and a little rock, each one orbiting Saturn like a tiny moon.", v={"type": "recap"})
L("They're hundreds of thousands of kilometres wide, but only about ten metres thick. Moons carve their gaps and shape their edges. And slowly, they're raining down onto the planet.")
L("Their origin and their age are still a mystery. And that makes them one of the most fascinating sights in the whole Solar System.", pause=0.6)

L("If you enjoyed this trip to Saturn, please share this video with a friend who loves space, and follow Scienxo for a new science video every day.",
  v={"type": "end", "next": "HOW ROCKETS WORK"})

ep = sys.argv[1] if len(sys.argv) > 1 else "long013"
os.makedirs(ep, exist_ok=True)
json.dump(S, open(f"{ep}/script.json", "w"), indent=1, ensure_ascii=False)
words = sum(len(x["text"].split()) for x in S)
print(len(S), "lines,", words, "spoken words")
