"""Long #9: The Sun Explained: Our Star from Core to Surface. Writes long009/script.json.
Usage: python3 examples/long009_make_script.py long009"""
import json, os, sys, re
S = []
SAY = {"Bethe": "Bay-tuh", "G2V": "G two V", "E = mc²": "E equals m c squared", "km/h": "kilometres per hour", "km/s": "kilometres per second"}
NUM = [("1.4 million", "one point four million"), ("1.3 million", "one point three million"), ("330,000", "three hundred and thirty thousand"),
       ("99.8%", "ninety-nine point eight percent"), ("150 million", "one hundred and fifty million"), ("300,000", "three hundred thousand"),
       ("8 minutes and 20 seconds", "eight minutes and twenty seconds"), ("4.6 billion", "four point six billion"), ("73%", "seventy-three percent"),
       ("25%", "twenty-five percent"), ("2%", "two percent"), ("15 million", "fifteen million"), ("150 times", "one hundred and fifty times"),
       ("0.7%", "zero point seven percent"), ("600 million", "six hundred million"), ("4 million", "four million"), ("1905", "nineteen oh five"),
       ("1920", "nineteen twenty"), ("1939", "nineteen thirty-nine"), ("1967", "nineteen sixty-seven"), ("170,000", "one hundred and seventy thousand"),
       ("70%", "seventy percent"), ("400 km", "four hundred kilometres"), ("5,500", "five thousand five hundred"), ("1,000", "a thousand"),
       ("10 minutes", "ten minutes"), ("11 years", "eleven years"), ("2024 and 2025", "twenty twenty-four and twenty twenty-five"),
       ("25 days", "twenty-five days"), ("36", "thirty-six"), ("1859", "eighteen fifty-nine"), ("400 km/s", "four hundred km/s"),
       ("2018", "twenty eighteen"), ("24 December 2024", "the twenty-fourth of December, twenty twenty-four"), ("6.1 million", "six point one million"),
       ("690,000", "six hundred and ninety thousand"), ("5 billion", "five billion"), ("a million degrees", "a million degrees")]

def spoken(cap):
    s = cap
    for a, b in NUM: s = s.replace(a, b)
    for a, b in SAY.items(): s = s.replace(a, b)
    return s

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
L("Every morning, it rises over the horizon and floods our world with light and warmth. Without it, there would be no plants, no weather, no liquid oceans, and no life.",
  v={"type": "title", "icon": "sun", "t": "THE SUN EXPLAINED", "t2": "OUR STAR FROM CORE TO SURFACE", "sub": "A journey inside the star that powers our world"})
L("We see it every day, yet most of us know surprisingly little about it. What is the Sun made of? How does it shine? And what is it like inside?")
L("Today on Scienxo, we're taking a journey through our star, from its blazing core to its strange, superheated atmosphere, and on to its distant future.", pause=0.6)

# ---------- 1 ----------
CH(1, "one", "MEET OUR STAR", "Meet our star")
L("The Sun is a star, a giant ball of hot, glowing gas. It's about 1.4 million kilometres across.", v={"type": "scale"})
L("That's about one hundred and nine times the width of Earth. If the Sun were a hollow ball, you could pour about 1.3 million Earths inside it.", pause=0.4)
L("It's heavy, too. The Sun is about 330,000 times more massive than Earth.", v={"type": "massbar"})
L("In fact, it contains 99.8% of all the mass in the solar system. Jupiter, Earth, and everything else together make up only the tiny remainder.")
L("All that mass creates powerful gravity, which holds eight planets, their moons, and countless asteroids and comets in orbit.", pause=0.4)
L("The Sun is about 150 million kilometres away from us.", v={"type": "lighttime"})
L("Light travels at nearly 300,000 kilometres every second, yet it still takes about 8 minutes and 20 seconds to reach us.")
L("So when you see the Sun, you see it as it was more than eight minutes ago. And remember: never look straight at it.", pause=0.4)
L("And here's a surprise. Despite its size, the Sun is a fairly ordinary star.",
  v={"type": "facts", "head": "A FAIRLY ORDINARY STAR", "items": ["Type G2V, often called a yellow dwarf", "Its true colour is white", "Billions of similar stars in our galaxy", "Some stars are far, far bigger"]})
L("Astronomers classify it as a G2V star, a type often called a yellow dwarf.")
L("But its true colour is white. It only looks yellow or orange from the ground, because our atmosphere scatters away some of its blue light.")
L("Our galaxy, the Milky Way, contains billions of stars quite like it.")
L("And some stars dwarf it completely. The red supergiant Betelgeuse, placed where the Sun is, would stretch beyond the orbit of Mars.", pause=0.6)

# ---------- 2 ----------
CH(2, "two", "BORN FROM A CLOUD", "Born from a cloud")
L("The Sun was born about 4.6 billion years ago, inside a vast cloud of gas and dust drifting through the galaxy.", v={"type": "nebula"})
L("Something, perhaps the shock wave from a nearby exploding star, made part of that cloud begin to collapse under its own gravity.")
L("As it fell inwards, the cloud spun faster and flattened into a disc. Most of the material gathered at the centre, growing hotter and denser, until a new star ignited.")
L("The leftover disc around it would later form the planets, including our own Earth.", pause=0.4)
L("Today, the Sun is made mostly of hydrogen, about 73% of its mass. Nearly all the rest is helium, around 25%.", v={"type": "composition"})
L("Only about 2% is made of heavier elements, such as oxygen, carbon, neon and iron.")
L("Hydrogen is the Sun's fuel. And to see how the Sun uses that fuel, we need to travel right to its centre.", pause=0.6)

# ---------- 3 ----------
CH(3, "three", "THE NUCLEAR FURNACE", "The nuclear furnace")
L("The core of the Sun reaches out to about a quarter of its radius. It is the most extreme place in the solar system.", v={"type": "layers", "hi": "core"})
L("The temperature there is about 15 million degrees Celsius, and the weight of all the layers above squeezes the gas until it's about 150 times denser than water.", pause=0.4)
L("In these conditions, atoms are stripped of their electrons, leaving bare nuclei racing around at tremendous speeds.", v={"type": "fusion"})
L("Hydrogen nuclei are single protons, and normally they repel each other, because they all carry a positive charge.")
L("But in the heat and pressure of the core, they sometimes collide so hard that they fuse together. This is nuclear fusion.")
L("Step by step, in a process called the proton-proton chain, four hydrogen nuclei become one nucleus of helium.", pause=0.4)
L("And here's the key. The helium nucleus weighs slightly less than the four protons that made it. About 0.7% of the mass seems to disappear.", v={"type": "emc2"})
L("That missing mass becomes energy, just as Albert Einstein's famous equation, E = mc², predicts.")
L("Because c, the speed of light, is such a huge number, a tiny amount of mass turns into an enormous amount of energy.")
L("Every second, the Sun fuses about 600 million tonnes of hydrogen into helium, and around 4 million tonnes of matter are converted into pure energy.", pause=0.4)
L("For a long time, nobody knew what powered the Sun.",
  v={"type": "timeline", "head": "WHO SOLVED THE SUN'S SECRET?", "items": [["1905", "Einstein: mass is energy"], ["1920", "Eddington suggests fusion"], ["1939", "Bethe works out the reactions"], ["1967", "Nobel Prize for Bethe"]]})
L("In 1905, Albert Einstein showed that mass and energy are linked.")
L("In 1920, the British astronomer Arthur Eddington suggested that the Sun might shine by fusing hydrogen into helium.")
L("In 1939, the physicist Hans Bethe worked out the nuclear reactions in detail.")
L("And in 1967, he received the Nobel Prize in Physics for that work.", pause=0.6)

# ---------- 4 ----------
CH(4, "four", "THE LONG JOURNEY OUT", "The long journey out")
L("The energy released in the core now sets off on a long journey to the surface. First, it must cross the radiative zone.", v={"type": "layers", "hi": "radiative"})
L("Here, the energy travels as light, mostly as high-energy gamma rays and X-rays. But the gas is so dense that light cannot travel far.", v={"type": "randomwalk"})
L("A photon moves a tiny distance, hits a particle, and is absorbed and sent off again in a random direction. Then it happens again, and again, and again.")
L("This zig-zag path is called a random walk. Estimates vary, but one detailed calculation suggests the energy can take around 170,000 years to work its way out.")
L("So the energy in the sunlight warming your face today began its journey long before the first cities were built.", pause=0.4)
L("About 70% of the way out, the gas becomes cooler, and the energy changes how it travels.", v={"type": "convection"})
L("In this convection zone, hot gas rises like bubbles in a pot of boiling soup. At the top it cools, then sinks back down, carrying heat upward in giant circulating currents.")
L("Compared with the slow crawl through the radiative zone, this part of the journey is quick.", pause=0.6)

# ---------- 5 ----------
CH(5, "five", "THE SURFACE", "The surface")
L("Finally, the energy reaches the photosphere, the layer we see as the Sun's surface. It isn't solid. It's a glowing layer of gas only about 400 km thick.", v={"type": "granules"})
L("Its temperature is about 5,500 degrees Celsius, and from here, light can finally escape freely into space.")
L("Through a telescope with a proper solar filter, the surface looks like boiling rice. These grains are called granules. Each is the top of a rising column of hot gas, and a typical one is about 1,000 kilometres across.")
L("Each granule lasts only around 10 minutes before it fades and a new one takes its place.", pause=0.4)
L("Sometimes, dark patches appear on the surface. These are sunspots.", v={"type": "sunspots"})
L("They look dark only because they are cooler than their surroundings, by well over 1,000 degrees. On their own, they would still glow brightly.")
L("Sunspots form where strong magnetic fields push up through the surface and hold back the hot gas rising from below. Some are larger than the whole Earth.", pause=0.4)
L("The number of sunspots rises and falls in a cycle that lasts about 11 years.", v={"type": "cycle"})
L("At the peak, called solar maximum, the Sun is at its most active. The most recent maximum arrived around 2024 and 2025.")
L("Sunspots also reveal that the Sun spins, but not like a solid ball. Its equator turns once in about 25 days, while the regions near the poles take about 36.", pause=0.6)

# ---------- 6 ----------
CH(6, "six", "A MYSTERIOUS ATMOSPHERE", "A mysterious atmosphere")
L("Above the photosphere lies the Sun's atmosphere. Its first layer is the chromosphere, a thin layer that glows a reddish pink.", v={"type": "eclipse"})
L("Beyond it stretches the corona, a pearly white halo of extremely thin gas that reaches millions of kilometres into space.")
L("Normally, the bright surface drowns them out. But during a total solar eclipse, when the Moon covers the Sun's disc, the corona suddenly appears, shimmering around the black Moon.", pause=0.4)
L("And the corona holds one of the biggest puzzles in solar science. You might expect it to be cooler than the surface, because it's farther from the core.", v={"type": "coronaheat"})
L("Instead, it's far hotter. The surface is about 5,500 degrees, but the corona reaches more than a million degrees Celsius.")
L("It's a bit like walking away from a campfire and feeling hotter. Scientists think magnetic energy, released in waves and countless tiny explosions, heats the corona, but exactly how is still being studied.", pause=0.6)

# ---------- 7 ----------
CH(7, "seven", "SOLAR STORMS", "Solar storms")
L("The Sun's magnetic fields are constantly twisted and tangled by its spinning, churning gas. Sometimes they snap and reconnect, releasing a huge burst of energy.", v={"type": "flare"})
L("A solar flare is a sudden, intense flash of light and radiation, one of the most powerful kinds of explosion in the solar system.")
L("Often, it comes with a coronal mass ejection, a gigantic cloud of magnetised gas hurled into space at millions of kilometres per hour.", pause=0.4)
L("Even on a calm day, the Sun blows a steady stream of charged particles into space. This is the solar wind, and it typically travels at around 400 km/s.", v={"type": "magneto"})
L("Luckily, Earth has a magnetic field that acts like an invisible shield, steering most of these particles around our planet.")
L("But some are channelled down near the poles, where they crash into gases in our atmosphere and make them glow. These are the beautiful northern and southern lights, the auroras.", pause=0.4)
L("Strong solar storms can also cause trouble. In 1859, during an event named after the astronomer Richard Carrington, telegraph systems failed, and auroras were seen far closer to the equator than usual.",
  v={"type": "bigdate", "d": "1859", "label": "The Carrington Event"})
L("Today, a storm like that could damage satellites and power grids, which is why scientists watch the Sun closely, every single day.", pause=0.6)

# ---------- 8 ----------
CH(8, "eight", "TOUCHING THE SUN", "Touching the Sun")
L("To understand the Sun better, NASA launched the Parker Solar Probe in 2018.", v={"type": "probe"})
L("It hides behind a thick carbon-composite heat shield, which keeps its instruments comfortably cool while the front glows in the Sun's fierce heat.")
L("On 24 December 2024, it flew just 6.1 million kilometres above the Sun's surface, closer than any spacecraft before it.")
L("At that moment, it was racing along at about 690,000 kilometres per hour, the fastest object ever built by humans.")
L("It flies right through the corona, collecting data that helps scientists understand the solar wind and the mystery of the super-hot corona.", pause=0.6)

# ---------- 9 ----------
CH(9, "nine", "THE SUN'S FUTURE", "The Sun's future")
L("The Sun is about 4.6 billion years old, roughly halfway through its life. It has enough hydrogen in its core to keep shining steadily for about 5 billion more years.", v={"type": "lifecycle"})
L("Over that time, it will slowly grow brighter. Eventually, when the hydrogen in its core runs out, the core will shrink and heat up, and the outer layers will swell enormously.")
L("The Sun will become a red giant, hundreds of times wider than it is today. It will swallow Mercury and Venus, and possibly even Earth.")
L("Later, it will gently shed its outer layers into space, forming a glowing shell of gas called a planetary nebula.")
L("What remains will be a white dwarf, a hot, dense core about the size of Earth, which will slowly cool and fade.", pause=0.6)

# ---------- recap + end ----------
L("So, let's recap our journey through the Sun.",
  v={"type": "facts", "head": "OUR STAR IN A NUTSHELL", "items": ["Core: a 15-million-degree fusion furnace", "Energy takes ages to escape", "Surface 5,500 °C, corona over 1 million °C", "Sunlight reaches us in about 8 minutes"]})
L("At its centre, a fusion furnace at 15 million degrees turns hydrogen into helium.")
L("The energy can take around 170,000 years to escape.")
L("The surface is about 5,500 degrees, but the corona above it is hotter than a million.")
L("And once the light breaks free, it reaches us in just over eight minutes.", pause=0.4)
L("So the next time you feel the warmth of sunshine on your skin, remember the incredible journey it has made, from the heart of a star, to you.", v={"type": "sunrise"}, pause=0.6)
L("If you enjoyed this journey into the Sun, please share this video with a friend, and follow Scienxo for a new science video every day.",
  v={"type": "end", "next": "VENUS: THE STRANGEST PLANET"})
L("Tomorrow, we visit Venus, a planet where a day is longer than a year. See you there!")

out = sys.argv[1] if len(sys.argv) > 1 else "long009"
os.makedirs(out, exist_ok=True)
json.dump(S, open(f"{out}/script.json", "w"), indent=1, ensure_ascii=False)
words = sum(len(d["text"].split()) for d in S)
print("lines", len(S), "spoken words", words)
for d in S:
    if re.search(r"\d", d["text"]): print("DIGITS LEFT:", d["text"][:120])
