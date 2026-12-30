"""Long #10: Venus: The Strangest Planet Next Door. Writes long010/script.json.
Usage: python3 examples/long010_make_script.py long010"""
import json, os, sys
S = []
SAY = {"km/h": "kilometres per hour", "°C": " degrees Celsius", "CO₂": "carbon dioxide", "DAVINCI": "Da Vinci", "VERITAS": "Veritas",
       "EnVision": "En-Vision", "Venera": "Venaira", "Maat Mons": "Maht Mons", "Zoozve": "Zooz-vay"}
NUM = [("12,100", "twelve thousand one hundred"), ("95%", "ninety-five percent"), ("38 million", "thirty-eight million"),
       ("243", "two hundred and forty-three"), ("225", "two hundred and twenty-five"), ("117", "one hundred and seventeen"),
       ("96.5%", "ninety-six point five percent"), ("3.5%", "three point five percent"), ("360", "three hundred and sixty"),
       ("460", "four hundred and sixty"), ("430", "four hundred and thirty"), ("327", "three hundred and twenty-seven"),
       ("90 times", "ninety times"), ("900 metres", "nine hundred metres"), ("50 kilometres", "fifty kilometres"),
       ("70 kilometres", "seventy kilometres"), ("4 Earth days", "four Earth days"), ("75%", "seventy-five percent"),
       ("100 times", "a hundred times"), ("1962", "nineteen sixty-two"), ("1970", "nineteen seventy"), ("1975", "nineteen seventy-five"),
       ("1982", "nineteen eighty-two"), ("127 minutes", "one hundred and twenty-seven minutes"), ("1990", "nineteen ninety"),
       ("98%", "ninety-eight percent"), ("1991", "nineteen ninety-one"), ("2023", "twenty twenty-three"), ("2020", "twenty twenty"),
       ("1978", "nineteen seventy-eight"), ("1610", "sixteen ten"), ("1769", "seventeen sixty-nine"), ("2004", "two thousand and four"), ("2012", "twenty twelve"),
       ("2117", "twenty-one seventeen"), ("1,600", "sixteen hundred"), ("1.8 times", "one point eight times"), ("2030s", "twenty-thirties"),
       ("4.6 billion", "four point six billion"), ("150 million", "one hundred and fifty million"), ("8 months", "eight months"),
       ("23 minutes", "twenty-three minutes"), ("30 minutes", "thirty minutes"), ("two hours", "two hours")]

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
L("After the Sun and the Moon, it's the brightest natural object in our sky. It shines like a lamp after sunset, or just before dawn.",
  v={"type": "title", "icon": "venus", "t": "VENUS", "t2": "THE STRANGEST PLANET NEXT DOOR", "sub": "Earth's twin, or Earth's evil twin?"})
L("It's Venus, our nearest planetary neighbour. It is almost the same size as Earth, and for centuries people imagined it might be a warm, wet world, full of life.")
L("The truth turned out to be far stranger. Today on Scienxo, we're travelling to Venus: a planet where a day is longer than a year, where the Sun rises in the west, and where the ground is hot enough to melt lead.", pause=0.6)

# ---------- 1 ----------
CH(1, "one", "EARTH'S TWIN?", "Earth's twin")
L("Venus is the second planet from the Sun, and it's often called Earth's twin.", v={"type": "twins"})
L("It's about 12,100 kilometres across, roughly 95% of Earth's width. Its mass is a little over eighty percent of Earth's, so its gravity is similar too.")
L("If you could stand on Venus, you would weigh about nine-tenths of what you weigh at home.", pause=0.4)
L("Venus also comes closer to Earth than any other planet. At its closest, it's about 38 million kilometres away.", v={"type": "closest"})
L("But that's where the family resemblance ends. Venus has no moons, no oceans, and no magnetic field like Earth's.", pause=0.4)
L("And it hides behind a thick blanket of clouds that never clears.",
  v={"type": "facts", "head": "VENUS AT A GLANCE", "items": ["Second planet from the Sun", "About 95% of Earth's width", "No moons and no oceans", "Covered in permanent clouds"]})
L("For a long time, those clouds kept the planet's secrets. Telescopes could see only a bright, featureless disc.")
L("Some scientists even guessed that steamy swamps or warm seas might lie hidden underneath.")
L("To discover what was really there, we needed radar, and spacecraft.", pause=0.6)

# ---------- 2 ----------
CH(2, "two", "A DAY LONGER THAN A YEAR", "A day longer than a year")
L("Here is Venus's most famous oddity. It spins incredibly slowly.", v={"type": "spin"})
L("One complete turn on its axis takes about 243 Earth days. That's the slowest spin of any planet in the solar system.")
L("Meanwhile, Venus travels once around the Sun in about 225 Earth days.", v={"type": "dayyear"})
L("So a single spin of Venus takes longer than a whole Venus year!", pause=0.4)
L("There's another twist. Venus spins backwards.", v={"type": "retro"})
L("Seen from above the Sun's north pole, almost every planet turns anticlockwise, in the same direction it orbits. Venus turns clockwise.")
L("Only Venus, and the tipped-over planet Uranus, break the pattern in such a dramatic way.", pause=0.4)
L("Because of this backwards spin, the Sun on Venus rises in the west and sets in the east.", v={"type": "sunpath"})
L("And because Venus spins and orbits at the same time, the time from one sunrise to the next is about 117 Earth days.")
L("So a single afternoon on Venus would last for weeks.", pause=0.4)
L("Why does Venus behave like this? Nobody knows for sure.", v={"type": "whyspin"})
L("One idea is that a giant collision, early in its history, knocked its spin around.")
L("Another is that the Sun's gravity, tugging on Venus's heavy atmosphere, slowly changed its rotation over billions of years. It may be a mixture of both.", pause=0.6)

# ---------- 3 ----------
CH(3, "three", "BEHIND THE CLOUDS", "Behind the clouds")
L("Let's take a closer look at the air on Venus. It's not like ours at all.", v={"type": "air"})
L("The atmosphere is about 96.5% carbon dioxide, with about 3.5% nitrogen, and just tiny traces of other gases.")
L("And there's an enormous amount of it. The atmosphere of Venus is roughly ninety times more massive than Earth's.", pause=0.4)
L("High above the ground, between about 50 kilometres and 70 kilometres up, lies a thick layer of clouds.", v={"type": "clouds"})
L("They are not made of water. They're made of tiny droplets of sulfuric acid.")
L("These bright clouds reflect about 75% of the sunlight that hits them. That's a big reason why Venus shines so brightly in our sky.", pause=0.4)
L("The clouds also move astonishingly fast.", v={"type": "superrotation"})
L("At the cloud tops, winds blow at up to 360 km/h, carrying the clouds all the way around the planet in about 4 Earth days.")
L("Remember, the planet itself takes 243 days to turn. So the upper atmosphere is spinning about sixty times faster than the ground beneath it.")
L("Scientists call this superrotation, and they're still working out exactly what drives it.")
L("Down at the surface, though, the thick air barely moves. Winds there are only a few kilometres per hour.", pause=0.6)

# ---------- 4 ----------
CH(4, "four", "THE HOTTEST PLANET", "The hottest planet")
L("Now we come to the most extreme fact about Venus. It is the hottest planet in the solar system.", v={"type": "hotter"})
L("Its surface is over 460°C, day and night, at the poles and at the equator. That's hot enough to melt lead.")
L("Mercury is closer to the Sun, yet its daytime side reaches only about 430°C, and its night side is freezing cold.")
L("Venus is about 1.8 times farther from the Sun than Mercury, but it's hotter. How can that be?", pause=0.4)
L("The answer is the greenhouse effect, taken to the extreme.", v={"type": "greenhouse"})
L("Some sunlight gets through the clouds and warms the ground. The warm ground then gives off heat as infrared radiation.")
L("On Earth, much of that heat escapes back to space. But on Venus, the thick carbon dioxide atmosphere traps it, like a blanket that never comes off.")
L("Heat builds up and up, until the surface is hotter than a pizza oven, everywhere on the planet.", pause=0.4)
L("Then there's the pressure.", v={"type": "pressure"})
L("Because the atmosphere is so massive, it presses down on the surface about 90 times harder than our air does on Earth.")
L("That's like being about 900 metres under the sea, deep enough to crush many submarines.")
L("At the surface, the air is so dense that it behaves less like a gas and more like a hot, heavy fluid.", pause=0.6)

# ---------- 5 ----------
CH(5, "five", "HOW VENUS WENT WRONG", "How Venus went wrong")
L("So how did Earth's twin end up like this? Many scientists think Venus may once have been much more like Earth.", v={"type": "runaway"})
L("Billions of years ago, when the young Sun was dimmer, Venus might even have had shallow oceans of liquid water.")
L("But Venus is closer to the Sun. As the Sun slowly grew brighter, the water may have started to evaporate.")
L("Water vapour is itself a greenhouse gas. More heat meant more vapour, and more vapour trapped more heat. This is called a runaway greenhouse effect.")
L("High in the atmosphere, sunlight split the water molecules apart, and the light hydrogen atoms escaped into space. The water was lost for ever.", pause=0.4)
L("There is evidence for this. In 1978, NASA's Pioneer Venus mission found that the hydrogen left on Venus contains about 100 times more heavy hydrogen, called deuterium, than Earth's water.", v={"type": "deuterium"})
L("That's exactly what you'd expect if lots of lighter hydrogen had escaped over time.")
L("However, not everyone agrees about the oceans. Some recent studies suggest Venus may have been too hot for liquid water, right from the very start.", pause=0.4)
L("What about the carbon dioxide? Earth actually has a similar amount of carbon to Venus.", v={"type": "carbon"})
L("But on Earth, most of it is locked away in rocks such as limestone, with help from oceans and living things.")
L("On Venus, with no oceans to help lock it away, the carbon stayed in the air. That's why Venus is a powerful warning about how a planet's climate can change.", pause=0.6)

# ---------- 6 ----------
CH(6, "six", "THE PLANET THAT DESTROYS MACHINES", "The planet that destroys machines")
L("Exploring Venus has been one of the hardest challenges in space science.",
  v={"type": "timeline", "head": "EXPLORING VENUS", "items": [["1962", "Mariner 2 flies past"], ["1970", "Venera 7 lands"], ["1975", "First surface photos"], ["1982", "Venera 13 in colour"], ["1990", "Magellan maps it"]]})
L("In 1962, NASA's Mariner 2 became the first spacecraft to successfully fly past another planet. It confirmed that Venus was extremely hot.")
L("In 1970, the Soviet Union's Venera 7 became the first spacecraft to land on another planet and send back data from the surface.")
L("In 1975, Venera 9 sent back the first photographs ever taken on the surface of another planet.")
L("In 1982, Venera 13 sent back colour pictures, showing flat slabs of rock under a yellow-orange sky.")
L("And in 1990, NASA's Magellan orbiter arrived. Using radar to see through the clouds, it mapped about 98% of the surface.", pause=0.4)
L("Landing on Venus is brutal.", v={"type": "lander"})
L("The heat and pressure crush and cook any machine. Venera 13 was designed to last about 30 minutes on the surface.")
L("Amazingly, it kept working for 127 minutes, a little over two hours, before it fell silent.")
L("No lander has survived longer on the surface of Venus. Its photographs are still some of the only close-up views we have.", pause=0.6)

# ---------- 7 ----------
CH(7, "seven", "A WORLD OF VOLCANOES", "A world of volcanoes")
L("So what did radar reveal beneath the clouds? A world shaped by volcanoes.", v={"type": "volcanoes"})
L("Venus has more volcanoes than any other planet in the solar system. More than 1,600 large volcanoes have been identified, along with countless smaller ones.")
L("Vast plains of hardened lava cover most of the planet.", pause=0.4)
L("Strangely, Venus has relatively few impact craters.", v={"type": "craters"})
L("That suggests much of its surface is young, perhaps only a few hundred million years old, which is recent for a planet that is about 4.6 billion years old.")
L("Lava flows seem to have repaved the planet, covering up older craters.", pause=0.4)
L("But are any of these volcanoes still active today? For a long time, nobody could say.", v={"type": "vent"})
L("Then, in 2023, two scientists took a fresh look at old Magellan radar images from 1991.")
L("They found a volcanic vent, near the volcano Maat Mons, that seemed to grow larger and change shape over about 8 months.")
L("The most likely explanation is a volcanic eruption. Other studies have since found signs of fresh lava flows.")
L("So Venus may be volcanically alive, right now.", pause=0.6)

# ---------- 8 ----------
CH(8, "eight", "LIFE IN THE CLOUDS?", "Life in the clouds")
L("The surface of Venus is far too hostile for life as we know it. But what about higher up?", v={"type": "cloudlife"})
L("About 50 kilometres above the ground, the pressure is similar to Earth's at sea level, and the temperature is surprisingly mild.")
L("Some scientists have wondered whether tiny microbes could float there, inside the cloud droplets. The acid would make it very tough, though.", pause=0.4)
L("In 2020, a team of astronomers reported detecting a gas called phosphine in Venus's clouds.", v={"type": "phosphine"})
L("On Earth, phosphine is linked to living things, so the news made headlines around the world.")
L("But other researchers questioned the result. Later observations found much less phosphine, or none at all, and the claim is still debated.")
L("Even if phosphine is there, it might come from chemistry or volcanoes that we don't yet understand.", pause=0.4)
L("To answer these questions, we'll need to go back.",
  v={"type": "facts", "head": "THE NEXT MISSIONS", "items": ["DAVINCI: a probe to dive through the air", "VERITAS: a NASA radar orbiter", "EnVision: a European orbiter", "Planned for the 2030s"]})
L("NASA's DAVINCI mission is designed to drop a probe through the atmosphere, tasting the gases all the way down.")
L("NASA's VERITAS, and the European Space Agency's EnVision, are planned orbiters that would map the surface in far greater detail.")
L("Their launch dates and budgets have shifted, but if they fly, they would be our first big new visits to Venus in decades.", pause=0.6)

# ---------- 9 ----------
CH(9, "nine", "VENUS IN OUR SKY", "Venus in our sky")
L("Finally, let's come back home, and look up.", v={"type": "phases"})
L("Venus is so bright that it's easy to spot. People have called it the morning star or the evening star, depending on when it appears.")
L("Through a telescope, Venus shows phases, just like the Moon. In 1610, Galileo Galilei observed them.")
L("Those phases were strong evidence that Venus orbits the Sun, not Earth, and they helped support the Sun-centred model of the solar system.", pause=0.4)
L("Sometimes, Venus passes directly between Earth and the Sun. We see it as a tiny black dot crossing the Sun's face. This is called a transit of Venus.", v={"type": "transit"})
L("In 1769, expeditions travelled around the world, including James Cook's voyage to Tahiti, to time a transit and help measure the distance to the Sun.")
L("The last two transits happened in 2004 and 2012. The next one won't happen until December 2117.", pause=0.4)
L("Venus is our closest planetary neighbour, and in some ways our twin. But it shows how differently two similar worlds can turn out.", v={"type": "recap"})
L("A slow, backwards spin. Acid clouds. Crushing pressure. Heat that melts lead. And perhaps, active volcanoes.")
L("The next time you see that bright light shining after sunset, remember: you're looking at the strangest planet next door.", pause=0.6)

L("If you enjoyed this journey to Venus, please share this video with a friend who loves space, and follow Scienxo for a new science video every day.",
  v={"type": "end", "next": "BLACK HOLES EXPLAINED"})

ep = sys.argv[1] if len(sys.argv) > 1 else "long010"
os.makedirs(ep, exist_ok=True)
json.dump(S, open(f"{ep}/script.json", "w"), indent=1, ensure_ascii=False)
words = sum(len(x["text"].split()) for x in S)
print(len(S), "lines,", words, "spoken words")
