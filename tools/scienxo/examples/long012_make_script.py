"""Long #12: The Moon Explained: Phases, Tides and Eclipses. Writes long012/script.json.
Usage: python3 examples/long012_make_script.py long012"""
import json, os, sys
S = []
SAY = {"Chang'e 4": "Chahng-uh four", "Chang'e": "Chahng-uh", "Theia": "Thee-uh", "Poya": "Poh-yah", "Luna 3": "Luna three",
       "Apollo 11": "Apollo eleven", "Apollo 17": "Apollo seventeen", "Artemis II": "Artemis two", "°C": " degrees Celsius",
       "km/h": "kilometres per hour"}
NUM = [("384,400", "three hundred and eighty-four thousand, four hundred"), ("3,474", "three thousand, four hundred and seventy-four"),
       ("4.5 billion", "four and a half billion"), ("29.5", "twenty-nine and a half"), ("27.3", "twenty-seven point three"),
       ("1.3 seconds", "one point three seconds"), ("3.8 centimetres", "three point eight centimetres"), ("2,000 km/h", "two thousand km/h"),
       ("120°C", "a hundred and twenty°C"), ("minus 130°C", "minus a hundred and thirty°C"), ("12 hours and 25 minutes", "twelve hours and twenty-five minutes"),
       ("50 minutes", "fifty minutes"), ("6 minutes and 23 seconds", "six minutes and twenty-three seconds"),
       ("1959", "nineteen fifty-nine"), ("1969", "nineteen sixty-nine"), ("1972", "nineteen seventy-two"), ("2019", "twenty nineteen"),
       ("2026", "twenty twenty-six"), ("2027", "twenty twenty-seven"), ("1500s", "fifteen hundreds"), ("1610", "sixteen ten"),
       ("400 times", "four hundred times"), ("30 Earths", "thirty Earths"), ("12 people", "twelve people"), ("50 countries", "fifty countries"),
       ("5 degrees", "five degrees"), ("59%", "fifty-nine percent"), ("2 August", "the second of August"), ("20 July", "the twentieth of July"),
       ("a quarter", "a quarter"), ("1/6", "one sixth"), ("10 days", "ten days"), ("4 astronauts", "four astronauts"), ("8 phases", "eight phases"),
       ("2 milliseconds", "two milliseconds"), ("every 100 years", "every hundred years")]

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
L("Every night, the Moon seems to change. A thin silver curve. A glowing half. A bright, round face. Then it slowly fades away again.",
  v={"type": "title", "icon": "moon", "t": "THE MOON", "t2": "PHASES, TIDES AND ECLIPSES", "sub": "Our closest neighbour in space"})
L("But the Moon isn't really changing shape at all. And it does far more than light up the night. It moves our oceans, it creates eclipses, and it even affects the length of our days.")
L("So let's explore the Moon: where it came from, why it has phases, how it makes the tides, and why eclipses happen.", pause=0.6)

# ---------- 1 ----------
CH(1, "one", "MEET THE MOON", "Meet the Moon")
L("The Moon is Earth's only natural satellite. It's about 3,474 kilometres across, a little more than a quarter of Earth's width.", v={"type": "meet"})
L("It's also much lighter. Its gravity is only about 1/6 of Earth's, so a jump that lifts you half a metre here would lift you about three metres on the Moon.")
L("On average, the Moon is about 384,400 kilometres away. That's a big gap. You could fit about 30 Earths in a row between us and the Moon.", v={"type": "distance"})
L("Even light, the fastest thing in the universe, takes about 1.3 seconds to make the trip.", pause=0.4)
L("The Moon has almost no atmosphere. There's no air to breathe, no wind, and no weather to wear things away.", v={"type": "temps"})
L("So the temperature swings are extreme. In sunlight, the ground can reach about 120°C. At night, it can drop to around minus 130°C, and even colder in deep craters near the poles.")
L("And here's the key to everything in this video: the Moon makes no light of its own. It shines only because it reflects sunlight back towards us.", pause=0.6)

# ---------- 2 ----------
CH(2, "two", "HOW THE MOON WAS BORN", "How the Moon was born")
L("So where did the Moon come from? The leading idea is called the giant impact hypothesis.", v={"type": "impact"})
L("About 4.5 billion years ago, when Earth was very young, scientists think a body about the size of Mars crashed into it. This lost world is often called Theia.")
L("The collision was so violent that it blasted huge amounts of melted and vaporised rock into space.")
L("That debris formed a glowing ring around Earth. Over time, gravity pulled the material together, and it clumped into the Moon.", pause=0.4)
L("Rocks brought back by astronauts support this story. They're surprisingly similar to rocks from Earth's outer layers, as you might expect if the two bodies share a violent past.",
  v={"type": "facts", "head": "CLUES TO THE MOON'S BIRTH", "items": ["Moon rocks match Earth's mantle", "The Moon has a small iron core", "Young Moon was covered in molten rock", "Computer models recreate the crash"]})
L("The Moon also has only a small iron core, and its young surface seems to have been covered by an ocean of melted rock.")
L("Scientists are still testing the details. But a giant collision is the best explanation we have so far.", pause=0.6)

# ---------- 3 ----------
CH(3, "three", "WHY THE MOON HAS PHASES", "Why the Moon has phases")
L("Now, the big question: why does the Moon change shape?", v={"type": "halflit"})
L("Think of a ball in sunlight. One half is always lit, and the other half is always in shadow. The Moon is exactly the same. At every moment, half of it is bathed in sunlight.")
L("What changes is how much of that bright half we can see from Earth.", pause=0.4)
L("The Moon travels around Earth, and as it moves, our view of its sunlit half changes.", v={"type": "orbit"})
L("When the Moon is between Earth and the Sun, its lit side faces away from us. We see almost nothing. This is the new moon.")
L("A quarter of the way around, we see half of the Moon's face lit up. Confusingly, this is called the first quarter, because the Moon has completed a quarter of its journey.")
L("When the Moon is on the far side of Earth from the Sun, we see its whole sunlit face. That's a full moon.")
L("Then the pattern runs in reverse, back through the last quarter, to a new moon again.", pause=0.4)
L("Altogether, there are eight main phases.", v={"type": "wheel"})
L("New moon, waxing crescent, first quarter and waxing gibbous. Waxing means growing.")
L("Then full moon, waning gibbous, last quarter and waning crescent. Waning means shrinking. Gibbous simply means more than half lit.")
L("One full cycle, from new moon to new moon, takes about 29.5 days.", pause=0.4)
L("But here's a twist. The Moon actually orbits Earth in about 27.3 days.", v={"type": "month"})
L("The phases take two days longer, because Earth is also moving around the Sun. The Moon has to travel a little further to line up with the Sun again.")
L("Have you ever noticed the dark part of a crescent moon glowing faintly? That's called earthshine: sunlight reflected from Earth onto the Moon, and back to us again.", v={"type": "earthshine"})
L("It was explained more than five hundred years ago by Leonardo da Vinci, in the early 1500s.", pause=0.4)
L("And here's a very common myth. The phases are not caused by Earth's shadow.", v={"type": "myth"})
L("Earth's shadow only falls on the Moon during a lunar eclipse, which is something quite different. We'll come back to that soon.", pause=0.6)

# ---------- 4 ----------
CH(4, "four", "THE FACE WE ALWAYS SEE", "The face we always see")
L("Look at the Moon on any night, and you'll always see the same pattern of dark and light patches.", v={"type": "locked"})
L("That's because the Moon spins on its axis exactly once for every trip around Earth. So the same side always faces us. Scientists call this tidal locking.")
L("Long ago, the Moon probably spun faster. But Earth's gravity stretched it slightly and slowed its spin, until it settled into this perfect rhythm.")
L("Because the Moon's orbit is a little tilted and stretched, it seems to rock gently. Over time, we can see about 59% of its surface from Earth.", pause=0.4)
L("The other side is often called the dark side of the Moon. But that's another myth.", v={"type": "farside"})
L("The far side gets just as much sunlight as the near side. During a new moon, when we see no light at all, the far side is in full daylight.")
L("Nobody saw the far side until 1959, when the Soviet probe Luna 3 sent back the first blurry photos. And in 2019, China's Chang'e 4 made the first soft landing there.", pause=0.6)

# ---------- 5 ----------
CH(5, "five", "HOW THE MOON MOVES THE OCEANS", "How the Moon moves the oceans")
L("If you've spent time at a beach, you've seen the sea slowly rise and fall. These are the tides, and the Moon is the main cause.", v={"type": "tides"})
L("The Moon's gravity pulls on the whole Earth, but it pulls hardest on the side facing the Moon, and weakest on the far side.")
L("That difference stretches Earth's oceans into two bulges: one facing the Moon, and one on the opposite side.")
L("As Earth spins, coastlines pass through both bulges. So most places get two high tides and two low tides each day.", pause=0.4)
L("High tides come about every 12 hours and 25 minutes, not exactly twelve, because the Moon moves along its orbit while Earth turns.", v={"type": "tideclock"})
L("It's the same reason the Moon rises about 50 minutes later each day, on average.", pause=0.4)
L("The Sun makes tides too, but they're less than half as strong as the Moon's.", v={"type": "springneap"})
L("At new moon and full moon, the Sun and Moon line up, and their pulls add together. We get extra high and extra low tides, called spring tides. They have nothing to do with the season.")
L("At the quarter moons, the Sun and the Moon pull at right angles, partly cancelling out. The difference between high and low tide is smaller. These are neap tides.", pause=0.6)

# ---------- 6 ----------
CH(6, "six", "ECLIPSES", "Eclipses")
L("Now for one of nature's greatest shows: eclipses.", v={"type": "solar"})
L("A solar eclipse happens at new moon, when the Moon passes directly between the Sun and Earth, and its shadow falls on our planet.")
L("Inside the darkest part of that shadow, the Moon covers the Sun completely. The sky turns dark in the middle of the day, and the Sun's glowing outer atmosphere, the corona, appears.")
L("Never look at the Sun directly, though. Even during a partial eclipse, you need proper eclipse glasses.", pause=0.4)
L("Total solar eclipses depend on an amazing coincidence.", v={"type": "coincidence"})
L("The Sun is about 400 times wider than the Moon. But it's also about 400 times farther away. So in our sky, they look almost exactly the same size.")
L("Because the Moon's distance changes, sometimes it looks slightly too small to cover the Sun. Then we see a bright ring of sunlight around it, called an annular eclipse.", pause=0.4)
L("A lunar eclipse is the opposite. It happens at full moon, when Earth passes directly between the Sun and the Moon.", v={"type": "lunar"})
L("Earth's shadow slowly covers the Moon. But during a total lunar eclipse, the Moon doesn't vanish. It often glows a deep coppery red.")
L("That's because Earth's atmosphere bends some sunlight into the shadow. Blue light is scattered away, and mostly red light gets through. In a way, the Moon is lit by all the sunrises and sunsets on Earth at once.", pause=0.4)
L("So why don't we get eclipses every month?", v={"type": "tilt"})
L("Because the Moon's orbit is tilted by about 5 degrees compared with Earth's path around the Sun. Most months, the Moon passes just above or below the Sun, or Earth's shadow.")
L("Only when a new or full moon happens near the points where the two paths cross do we get an eclipse.")
L("And a big one is coming. On 2 August 2027, a total solar eclipse will cross parts of Spain, North Africa and the Middle East. Near Luxor, in Egypt, the total phase will last about 6 minutes and 23 seconds.", pause=0.6)

# ---------- 7 ----------
CH(7, "seven", "THE MOON IS DRIFTING AWAY", "The Moon is drifting away")
L("Here's something surprising. The Moon is slowly moving away from us.", v={"type": "drift"})
L("Apollo astronauts left special mirrors on the Moon. Scientists on Earth still fire lasers at them, and time how long the light takes to bounce back.")
L("Those measurements show the Moon is drifting away by about 3.8 centimetres every year. That's roughly as fast as your fingernails grow.", pause=0.4)
L("The cause is the tides. The ocean bulges are dragged slightly ahead of the Moon by Earth's spin, and they tug the Moon forward, nudging it into a higher orbit.", v={"type": "daylength"})
L("At the same time, the tides act like a brake on Earth. Our days are getting longer, by roughly 2 milliseconds every 100 years.")
L("It's too small to notice. But hundreds of millions of years ago, a day on Earth was only around twenty-two hours long.", pause=0.4)
L("The Moon helps Earth in another way, too. Its gravity keeps Earth's tilt fairly steady, which helps to keep our seasons stable over long periods of time.", v={"type": "wobble"}, pause=0.6)

# ---------- 8 ----------
CH(8, "eight", "HUMANS AND THE MOON", "Humans and the Moon")
L("For thousands of years, people have used the Moon to keep time.", v={"type": "calendar"})
L("Even the word month comes from the same ancient root as Moon. Many calendars still follow the Moon's phases, including the Islamic and Chinese calendars.")
L("In Sri Lanka, every full moon day is a public holiday, called Poya.", pause=0.4)
L("In 1610, Galileo turned a telescope to the Moon and saw mountains and craters. It wasn't a perfect, smooth globe. It was a world.", v={"type": "galileo"}, pause=0.4)
L("Then humans went there ourselves.",
  v={"type": "timeline", "head": "JOURNEYS TO THE MOON", "items": [["1959", "Luna 3 sees far side"], ["1969", "First Moon landing"], ["1972", "Last Apollo landing"], ["2019", "Landing on the far side"], ["2026", "Artemis II flyby"]]})
L("In 1959, Luna 3 gave us our first look at the far side.")
L("On 20 July 1969, the crew of Apollo 11 landed, and Neil Armstrong and Buzz Aldrin became the first people to walk on another world.")
L("By the end of 1972, 12 people had walked on the Moon. Nobody has been back since.")
L("In 2019, Chang'e 4 touched down on the far side.")
L("And in April 2026, 4 astronauts on NASA's Artemis II mission flew around the Moon, the first crew to travel there in more than fifty years.", pause=0.4)
L("Their footprints are still up there. With no wind or rain on the Moon, the Apollo footprints could last for millions of years.", v={"type": "footprint"}, pause=0.6)

# ---------- recap ----------
L("So, the Moon never really changes shape. We just see different parts of its sunlit half as it travels around us.", v={"type": "recap"})
L("Its gravity lifts our oceans into tides, it lines up with the Sun to create eclipses, and it's slowly drifting away, making our days a tiny bit longer.")
L("The next time you see a crescent, or a full moon rising, you'll know exactly what's happening up there.", pause=0.6)

L("If you enjoyed this journey to the Moon, please share this video with a friend who loves space, and follow Scienxo for a new science video every day.",
  v={"type": "end", "next": "SATURN'S RINGS"})

ep = sys.argv[1] if len(sys.argv) > 1 else "long012"
os.makedirs(ep, exist_ok=True)
json.dump(S, open(f"{ep}/script.json", "w"), indent=1, ensure_ascii=False)
words = sum(len(x["text"].split()) for x in S)
print(len(S), "lines,", words, "spoken words")
