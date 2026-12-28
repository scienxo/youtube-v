"""Long #8: Why Is Space Dark? The Mystery of the Night Sky (Olbers' paradox). Writes long008/script.json."""
import json, os
S = []
SAY = {"Chéseaux": "Shay-zoh", "CMB": "C M B", "km": "kilometres"}
NUM = [("13.8 billion", "thirteen point eight billion"), ("300,000", "three hundred thousand"), ("2.5 million", "two and a half million"),
       ("380,000", "three hundred and eighty thousand"), ("1,100", "eleven hundred"), ("1576", "fifteen seventy-six"), ("1610", "sixteen ten"),
       ("1720", "seventeen twenty"), ("1744", "seventeen forty-four"), ("1823", "eighteen twenty-three"), ("1848", "eighteen forty-eight"),
       ("1901", "nineteen oh one"), ("1929", "nineteen twenty-nine"), ("1964", "nineteen sixty-four"), ("1965", "nineteen sixty-five"),
       ("1978", "nineteen seventy-eight"), ("1987", "nineteen eighty-seven"), ("1998", "nineteen ninety-eight"), ("2021", "twenty twenty-one"),
       ("1802", "eighteen oh two"), ("1807", "eighteen oh seven"), ("1/100", "one percent"),
       ("about 3,000 °C", "about three thousand degrees Celsius"), ("-270 °C", "minus two hundred and seventy degrees Celsius"),
       ("2.7 degrees", "two point seven degrees"), ("8 minutes", "eight minutes"), ("1%", "one percent")]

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
    L(f"Chapter {words}. {nice}.", v={"type": "chapter", "n": str(n), "t": title}, pause=0.6)
    S[-1]["text"] = f"Chapter {words}. {nice}."; S[-1].pop("cap", None)

# ---------- intro ----------
L("Step outside on a clear night, far from the city lights, and look up. You will see thousands of stars, scattered across a deep, black sky.",
  v={"type": "title", "icon": "space", "t": "WHY IS SPACE DARK?", "t2": "THE MYSTERY OF THE NIGHT SKY", "sub": "Olbers' paradox and the age of the universe"})
L("It seems like the most obvious thing in the world. The Sun has set, so of course it is dark.")
L("But for more than four hundred years, that simple darkness puzzled some of the greatest minds in science. And the answer turned out to tell us something enormous: that the universe had a beginning.")
L("Today on Scienxo: why space is black, the famous puzzle known as Olbers' paradox, and how a dark night sky reveals the story of the whole cosmos.", pause=0.6)

# ---------- 1 ----------
CH(1, "one", "A BLACK SKY AT NOON", "A black sky at noon")
L("Let's start with an easier question. Why is the sky blue during the day, but black in space, even when the Sun is shining?", v={"type": "scatter"})
L("Sunlight looks white, but it is a mixture of every colour of the rainbow. When it enters our atmosphere, it bumps into the tiny molecules of nitrogen and oxygen in the air.")
L("Those molecules scatter short, blue wavelengths much more strongly than long, red ones. This is called Rayleigh scattering.")
L("So blue light bounces around the sky and reaches your eyes from every direction. That is why the whole sky glows blue.", pause=0.4)
L("Now go up into space. Above the atmosphere there is almost no air, so there is nothing to scatter the sunlight.", v={"type": "astro"})
L("Light travels straight from the Sun, past the astronaut, and on into the distance. Unless it hits something, like the Earth, a spacecraft or the astronaut's helmet, it never reaches their eyes.")
L("So astronauts see a blazing Sun, sitting in a pitch black sky. On the Moon, which has no real atmosphere, the sky is black even at midday.", pause=0.4)
L("That explains why space looks black next to a bright Sun. But it leaves a much deeper mystery. Look away from the Sun, out into the universe, and there are countless stars. Why don't they light up the sky?", pause=0.6)

# ---------- 2 ----------
CH(2, "two", "THE PARADOX", "The paradox")
L("Imagine a universe that goes on forever in every direction. It has always existed, it never changes, and it is filled evenly with stars.", v={"type": "infinite"})
L("Now pick any direction in the sky and follow it outwards, like a straight line. Sooner or later, that line must hit a star.")
L("Do the same for the next direction, and the next. In a universe like this, every single line of sight ends on the surface of a star.", pause=0.4)
L("Here is a way to picture it. Imagine standing in the middle of a huge forest.", v={"type": "forest"})
L("Near you, you can see gaps between the trees. But if the forest is big enough, every gap is filled by a more distant trunk. Wherever you look, your view ends on a tree.")
L("Stars would do the same. The whole sky would be one solid wall of starlight, as bright as the surface of the Sun, day and night.", pause=0.4)
L("But wait, you might say. Distant stars look fainter. Surely that helps?", v={"type": "shells"})
L("It does not. A star twice as far away looks four times fainter. But imagine the sky divided into thin shells, like the layers of an onion.")
L("A shell twice as far away is bigger, and holds four times as many stars. Four times as many stars, each four times fainter, give exactly the same amount of light.")
L("So every shell adds the same brightness, and in an endless universe there are endless shells. The sky should blaze.", pause=0.4)
L("But it doesn't. The night sky is dark. Something in this picture must be wrong. This contradiction is called Olbers' paradox.", pause=0.6)

# ---------- 3 ----------
CH(3, "three", "FOUR CENTURIES OF PUZZLING", "Four centuries of puzzling")
L("The puzzle is named after the German astronomer Heinrich Olbers, but he was far from the first to notice it.",
  v={"type": "timeline", "head": "WHO ASKED THE QUESTION?", "items": [["1576", "Thomas Digges: infinite stars"], ["1610", "Johannes Kepler: a finite universe?"], ["1720", "Edmond Halley"], ["1744", "Jean-Philippe de Chéseaux"], ["1823", "Heinrich Olbers"]]})
L("In 1576, the English astronomer Thomas Digges described a universe with stars scattered endlessly through space.")
L("In 1610, Johannes Kepler used the dark night sky as an argument against that idea. If the sky is dark, he reasoned, the universe of stars must be finite.")
L("Around 1720, Edmond Halley, famous for his comet, wrote about the problem too.")
L("In 1744, the Swiss astronomer Jean-Philippe de Chéseaux worked out that an endless field of stars would make the sky blindingly bright.")
L("And in 1823, Heinrich Olbers, a doctor from Bremen who studied the sky at night, wrote about it again. His name stuck to the puzzle in the twentieth century.", pause=0.4)
L("Olbers was a skilled astronomer. He discovered two of the largest asteroids, Pallas in 1802 and Vesta in 1807.",
  v={"type": "person", "name": "HEINRICH OLBERS", "items": ["Born 1758, near Bremen, Germany", "A doctor who studied the stars at night", "Discovered Pallas and Vesta", "Wrote about the dark sky in 1823"]})
L("And he had a suggestion for solving the paradox. Perhaps, he said, clouds of dust and gas between the stars block the distant starlight.", pause=0.6)

# ---------- 4 ----------
CH(4, "four", "ANSWERS THAT DON'T WORK", "Answers that don't work")
L("Olbers' idea sounds sensible. Space really does contain dust, and it really does block some starlight. But it cannot solve the paradox.", v={"type": "dust"})
L("When dust absorbs light, it absorbs energy, and it warms up. In a universe that has existed forever, the dust would keep absorbing starlight until it became as hot as the stars themselves.")
L("Then the dust would glow just as brightly as the stars. The sky would still blaze. Hiding the light only moves the problem somewhere else.", pause=0.4)
L("Others suggested that nearby stars might simply hide the ones behind them. But that does not help either.",
  v={"type": "facts", "head": "WHY THESE IDEAS FAIL", "items": ["Dust heats up and glows", "Hidden stars: the sky is still full", "A finite cluster: we see galaxies everywhere", "Fainter stars: more of them"]})
L("If every line of sight already ends on a star, it does not matter which star it is. The sky is still covered.")
L("Kepler's idea, a limited collection of stars surrounded by empty darkness, is closer. Our own galaxy, the Milky Way, does have an edge.")
L("But today, telescopes see galaxies in every direction we look, as far as they can see. Hundreds of billions of them. The universe does not seem to run out.", pause=0.6)

# ---------- 5 ----------
CH(5, "five", "LIGHT TAKES TIME", "Light takes time")
L("The real clue is something we now take for granted. Light does not arrive instantly. It travels at about 300,000 km every second.", v={"type": "lightspeed"})
L("That is incredibly fast, but space is incredibly big. Light from the Sun takes about 8 minutes to reach us.")
L("Light from the Andromeda galaxy, our large neighbour, takes about 2.5 million years.")
L("So when you look far into space, you are also looking back in time. You see distant galaxies as they were when their light set off.", pause=0.4)
L("Surprisingly, one of the first people to see how this solves the paradox was not a scientist, but a writer: Edgar Allan Poe.", v={"type": "poe"})
L("In 1848, in a long prose poem called Eureka, Poe suggested that the darkness could be explained if light from the most distant stars had not yet had time to reach us.")
L("Then, in 1901, the physicist Lord Kelvin did the calculations. He showed that to cover the whole sky, we would need to see stars much farther away than light could have travelled in the time that stars have existed.")
L("In other words, the sky is dark because the universe is not old enough for the starlight to fill it.", pause=0.6)

# ---------- 6 ----------
CH(6, "six", "THE UNIVERSE HAD A BEGINNING", "The universe had a beginning")
L("In the twentieth century, astronomers discovered why the universe has a limited age.", v={"type": "expand"})
L("In 1929, Edwin Hubble and others showed that distant galaxies are moving away from us, and the farther away they are, the faster they recede. The universe is expanding.")
L("Run that expansion backwards, and everything comes together in a hot, dense beginning: the Big Bang.")
L("Today, the best measurements say the universe is about 13.8 billion years old.", v={"type": "horizon"})
L("That means there is a limit to how far we can see. Light from beyond that limit simply has not had time to arrive. The region we can see is called the observable universe.")
L("Go back to the forest. Imagine it is not endless, and you can only see trees whose light has reached you. Beyond a certain distance, there are gaps everywhere, and through those gaps you see darkness.", pause=0.4)
L("There is a second reason too. Stars do not shine forever. A star like the Sun lasts about ten billion years, and many stars burn out much sooner.", v={"type": "lifetime"})
L("Stars simply do not live long enough, or pour out enough energy, to fill all of space with bright light.")
L("In his 1987 book, Darkness at Night, the cosmologist Edward Harrison argued that this, the limited age of the universe and of its stars, is the main reason the night is dark.", pause=0.6)

# ---------- 7 ----------
CH(7, "seven", "STRETCHED LIGHT", "Stretched light")
L("The expanding universe adds one more effect. As light travels through expanding space, its waves are stretched.", v={"type": "redshift"})
L("Stretched light has a longer wavelength. Blue light becomes red, and red light becomes infrared, which our eyes cannot see. Astronomers call this redshift.")
L("Stretched light also carries less energy. So the most distant galaxies are dimmed even more, and pushed out of the colours our eyes can detect.", pause=0.4)
L("This is one reason the James Webb Space Telescope, launched in 2021, was built to see infrared light.", v={"type": "webb"})
L("The light from the earliest galaxies has been stretched so much that it now arrives as infrared. To see the young universe, you have to look beyond the rainbow.", pause=0.6)

# ---------- 8 ----------
CH(8, "eight", "THE SKY THAT GLOWS", "The sky that glows")
L("And now for the most beautiful twist in the story. In one sense, Olbers was right. The whole sky really is glowing, in every direction.", v={"type": "early"})
L("In its first few hundred thousand years, the universe was filled with a hot, glowing fog of gas. Light could not travel far before bouncing off free electrons.")
L("About 380,000 years after the Big Bang, the universe cooled to about 3,000 °C. Atoms formed, the fog cleared, and light was set free.")
L("At that moment, the entire sky was as bright and hot as the surface of a star. Olbers' bright sky really happened, long ago.", pause=0.4)
L("Since then, the universe has stretched by about 1,100 times. That ancient light has been stretched from a bright glow into faint microwaves.", v={"type": "cmb"})
L("Today it is called the cosmic microwave background. It has a temperature of only about 2.7 degrees above absolute zero, about -270 °C.")
L("It was discovered by accident in 1964 by Arno Penzias and Robert Wilson, two radio engineers at Bell Labs in New Jersey.", v={"type": "horn"})
L("Their huge horn-shaped antenna picked up a faint hiss that came from every direction, day and night. They even cleaned out pigeon droppings, but the hiss stayed.")
L("It was the afterglow of the Big Bang, and in 1978 they shared the Nobel Prize in Physics for finding it.", pause=0.4)
L("You may even have seen it yourself. On old televisions tuned between channels, a small part of the snowy static, roughly 1%, came from this ancient light.", v={"type": "static"})
L("If our eyes could see microwaves, the night sky would not be dark at all. It would glow evenly from horizon to horizon.", pause=0.6)

# ---------- 9 ----------
CH(9, "nine", "WHAT THE DARK TELLS US", "What the dark tells us")
L("So why is space dark? Let's put it all together.",
  v={"type": "facts", "head": "WHY THE NIGHT IS DARK", "items": ["The universe is 13.8 billion years old", "Light has had limited time to reach us", "Stars burn out", "Expansion stretches and dims light"]})
L("The universe had a beginning, about 13.8 billion years ago, so light from most of space has not had time to reach us.")
L("Stars do not live forever, and cannot fill space with light. And the expansion of space stretches and dims the light from the most distant places.")
L("The oldest light of all has been stretched into microwaves, invisible to our eyes. That is why the sky looks black between the stars.", pause=0.4)
L("And the story is not over. In 1998, astronomers found that the expansion of the universe is speeding up.", v={"type": "future"})
L("Over many billions of years, distant galaxies will move away faster and faster. Their light will be stretched more and more, until they fade from view.")
L("Far in the future, astronomers in our part of the cosmos may see a much emptier, darker sky than we do today.", pause=0.4)
L("So the next time you step outside on a clear night, remember: the darkness between the stars is not empty nothing. It is evidence. It tells us the universe had a beginning.", v={"type": "recap"})
L("A question a child could ask turned out to have one of the biggest answers in science.", pause=0.6)
L("If you enjoyed this video, please share it with a friend who loves the night sky, and follow Scienxo for a new science video every day. Tomorrow: how big is the Sun, really?",
  v={"type": "end", "next": "How Big Is the Sun?"})

os.makedirs("long008", exist_ok=True)
json.dump(S, open("long008/script.json", "w"), indent=1, ensure_ascii=False)
print("lines", len(S), "words", sum(len(d["text"].split()) for d in S))
