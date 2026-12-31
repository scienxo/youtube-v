"""Long #11: Black Holes Explained: Where Space and Time Break. Writes long011/script.json.
Usage: python3 examples/long011_make_script.py long011"""
import json, os, sys
S = []
SAY = {"km/s": "kilometres per second", "Schwarzschild": "Shwarts-shild", "Laplace": "La-plahss", "Penrose": "Pen-rose",
       "Genzel": "Gent-sel", "Sagittarius A*": "Sagittarius A star", "M87*": "M eighty-seven star", "M87": "M eighty-seven",
       "LIGO": "Lie-go", "Cygnus X-1": "Cygnus X one", "Gaia BH1": "Gaia B H one", "S2": "S two"}
NUM = [("11.2", "eleven point two"), ("299,792", "two hundred and ninety-nine thousand, seven hundred and ninety-two"),
       ("9 millimetres", "nine millimetres"), ("2 centimetres", "two centimetres"), ("6 kilometres", "six kilometres"),
       ("1,400,000", "one point four million"), ("1970s", "nineteen-seventies"), ("1783", "seventeen eighty-three"), ("1796", "seventeen ninety-six"),
       ("1915", "nineteen fifteen"), ("1916", "nineteen sixteen"), ("1939", "nineteen thirty-nine"), ("1964", "nineteen sixty-four"),
       ("1967", "nineteen sixty-seven"), ("1971", "nineteen seventy-one"), ("1974", "nineteen seventy-four"), ("1990", "nineteen ninety"),
       ("2015", "twenty fifteen"), ("2016", "twenty sixteen"), ("2017", "twenty seventeen"), ("2019", "twenty nineteen"),
       ("2020", "twenty twenty"), ("2022", "twenty twenty-two"), ("100 million", "a hundred million"),
       ("4 million", "four million"), ("27,000", "twenty-seven thousand"), ("16 years", "sixteen years"),
       ("21 times", "twenty-one times"), ("7,000", "seven thousand"), ("1,600", "sixteen hundred"),
       ("36", "thirty-six"), ("29", "twenty-nine"), ("62", "sixty-two"), ("1.3 billion", "one point three billion"),
       ("6.5 billion", "six point five billion"), ("55 million", "fifty-five million"), ("13.8 billion", "thirteen point eight billion"),
       ("3,000 kilometres", "three thousand kilometres"), ("20 times", "twenty times"), ("a 1,000th", "a thousandth"),
       ("millions of degrees", "millions of degrees")]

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
L("Somewhere out in space, there are places where gravity has won completely. Places so dark that nothing, not even light, can ever escape.",
  v={"type": "title", "icon": "blackhole", "t": "BLACK HOLES", "t2": "WHERE SPACE AND TIME BREAK", "sub": "The darkest objects in the universe"})
L("We call them black holes. They bend space, slow down time, and can swallow entire stars.")
L("For a long time, many scientists doubted they were real. Today, we can hear them collide, and we've even taken their picture. So let's find out what black holes really are.", pause=0.6)

# ---------- 1 ----------
CH(1, "one", "WHAT IS A BLACK HOLE?", "What is a black hole")
L("To understand a black hole, start with something simple. Throw a ball into the air, and gravity pulls it back down.", v={"type": "escape"})
L("Throw it faster, and it goes higher. Throw it at about 11.2 km/s, and it would escape Earth's gravity completely. That's called the escape speed.")
L("Now imagine a place where the escape speed is faster than light itself, which travels at about 299,792 km/s. Nothing could ever get out. That place is a black hole.", pause=0.4)
L("What makes gravity that strong? Squeezing a lot of mass into a very small space.", v={"type": "compress"})
L("If you could crush the whole Earth into a ball less than 2 centimetres across, roughly the size of a marble, it would become a black hole.")
L("To do the same to the Sun, which is about 1,400,000 kilometres wide, you'd need to squeeze it into a ball only about 6 kilometres across.", pause=0.4)
L("So a black hole isn't really a hole at all. It's an enormous amount of matter, packed so tightly that its gravity traps everything nearby, even light.",
  v={"type": "facts", "head": "A BLACK HOLE IS...", "items": ["Mass squeezed into a tiny space", "Gravity stronger than anywhere else", "Escape speed faster than light", "Not a hole: matter packed tight"]})
L("And because no light can escape, the black hole itself is completely black and invisible.", pause=0.6)

# ---------- 2 ----------
CH(2, "two", "FROM DARK STARS TO EINSTEIN", "From dark stars to Einstein")
L("The idea is surprisingly old. In 1783, an English clergyman and scientist named John Michell had a bold thought.", v={"type": "darkstar"})
L("He imagined a star so massive that its escape speed was faster than light. Its light would fall back, like a ball thrown upwards. He called them dark stars.")
L("In 1796, the French scientist Pierre-Simon Laplace suggested a similar idea. But for more than a century, it was little more than a curiosity.", pause=0.4)
L("Then, in 1915, Albert Einstein published his general theory of relativity, and changed how we think about gravity.", v={"type": "warp"})
L("Einstein showed that mass bends space and time together, which we call spacetime. A planet or a star makes a dip in spacetime, a bit like a heavy ball on a stretched rubber sheet.")
L("Objects, and even light, follow those curves. That's what we feel as gravity.", pause=0.4)
L("Just weeks later, a German astronomer named Karl Schwarzschild found an exact solution to Einstein's equations, while serving as a soldier in the First World War.", v={"type": "schwarz"})
L("It described a point of mass with a strange boundary around it, a distance from which nothing could return. Today, we call that distance the Schwarzschild radius.", pause=0.4)
L("Even Einstein doubted that nature would really make such objects.",
  v={"type": "timeline", "head": "THE IDEA GROWS", "items": [["1783", "Michell's dark stars"], ["1915", "Relativity"], ["1916", "Schwarzschild's solution"], ["1939", "Stars can collapse"], ["1967", "The name black hole"]]})
L("In 1783, Michell imagined dark stars. In 1915, Einstein published his theory, and in 1916, Schwarzschild's solution appeared in print.")
L("In 1939, Robert Oppenheimer and Hartland Snyder showed that a massive dying star could collapse forever under its own gravity.")
L("And in 1967, the physicist John Wheeler helped popularise a catchy new name: black hole.", pause=0.6)

# ---------- 3 ----------
CH(3, "three", "HOW BLACK HOLES ARE BORN", "How black holes are born")
L("So how does nature build a black hole? Many begin with the death of a giant star.", v={"type": "starlife"})
L("A star is a constant tug of war. Gravity tries to crush it inward, while the energy from nuclear fusion in its core pushes outward.")
L("When a very massive star, often around twenty times the mass of the Sun or more, runs out of fuel, that outward push fails.")
L("The core collapses in a fraction of a second. The outer layers can blast away in a huge explosion called a supernova.")
L("If the leftover core is heavy enough, nothing can stop the collapse. It shrinks, and shrinks, until a black hole is born.", pause=0.4)
L("These are called stellar black holes. They usually weigh between a few and a few dozen times the mass of the Sun.", v={"type": "sizes"})
L("Astronomers estimate there may be around 100 million of them in our Milky Way galaxy alone, though most are hard to spot.")
L("Then there are the giants: supermassive black holes. They weigh millions, or even billions, of times as much as the Sun.")
L("Almost every large galaxy seems to have one at its centre. How they grew so big, so early in the history of the universe, is still one of astronomy's great puzzles.", pause=0.6)

# ---------- 4 ----------
CH(4, "four", "INSIDE A BLACK HOLE", "Inside a black hole")
L("Let's look at the parts of a black hole, from the outside in.", v={"type": "anatomy"})
L("Many black holes are surrounded by an accretion disc: gas and dust spiralling inward, rubbing together and heating up to millions of degrees. It glows brightly, often in X-rays.")
L("Closer in is the photon sphere, where gravity is so strong that light can travel in a circle around the black hole.")
L("Then comes the event horizon. This is the point of no return. Once anything crosses it, there's no way back out.")
L("And at the very centre, according to Einstein's theory, lies the singularity, where all the mass is crushed to an infinitely small point.")
L("Most physicists think that's a sign our theories break down there. To understand it, we'll need a theory that combines gravity with quantum physics.", pause=0.4)
L("Here's a common myth: black holes are not cosmic vacuum cleaners. They don't suck everything in.", v={"type": "nosuck"})
L("If the Sun were magically replaced by a black hole with exactly the same mass, Earth would keep orbiting just as it does now. It would only get very dark and cold.")
L("You have to get very close to a black hole before its gravity becomes truly extreme.", pause=0.6)

# ---------- 5 ----------
CH(5, "five", "FALLING IN", "Falling in")
L("So what would happen if you fell into a black hole? Let's imagine it, safely.", v={"type": "spaghetti"})
L("Suppose you fall in feet first. Your feet are closer to the black hole than your head, so they're pulled much harder.")
L("That difference in pull is called a tidal force. Near a small black hole, it would stretch you long and thin, like spaghetti. Scientists really call this spaghettification.")
L("Strangely, it's the giant black holes that are gentler. Their tidal forces at the horizon are weaker, so you could cross the event horizon in one piece, at least for a while.", pause=0.4)
L("Now, imagine a friend is watching you from far away.", v={"type": "timewarp"})
L("Einstein's theory says that strong gravity slows down time. Your friend would see your clock ticking slower and slower as you got closer to the horizon.")
L("Your image would grow redder and dimmer, and you'd seem to freeze at the edge, before fading from view.")
L("But for you, time would feel completely normal. You would cross the horizon without noticing anything special at that moment.")
L("This slowing of time near gravity is real. Even here on Earth, satellite navigation systems have to correct for it.", pause=0.6)

# ---------- 6 ----------
CH(6, "six", "FINDING THE INVISIBLE", "Finding the invisible")
L("If black holes are black, how do we find them? We watch what they do to things around them.", v={"type": "xray"})
L("In 1964, a rocket-borne detector found a powerful source of X-rays in the constellation Cygnus. It was named Cygnus X-1.")
L("Astronomers later found a giant blue star there, orbiting something invisible. In the early 1970s, they realised that its unseen partner was too heavy to be anything but a black hole.")
L("The black hole is pulling gas off its companion star. As that gas swirls inward, it gets so hot that it shines in X-rays. Today, Cygnus X-1 is thought to be about 21 times the mass of the Sun.", pause=0.4)
L("We can find the biggest black holes by watching stars move.", v={"type": "orbits"})
L("For decades, two teams, led by Reinhard Genzel and Andrea Ghez, tracked stars racing around the centre of our galaxy.")
L("One star, called S2, completes an orbit in about 16 years. Their paths revealed an invisible object of about 4 million Suns, packed into a tiny space.")
L("This is Sagittarius A*, the supermassive black hole at the heart of the Milky Way, about 27,000 light-years from us.")
L("In 2020, Genzel and Ghez shared the Nobel Prize in Physics, together with Roger Penrose, who showed that black holes are a natural result of Einstein's theory.", pause=0.4)
L("Black holes can also be found from the way they tug on a companion star. The closest one known, Gaia BH1, is only about 1,600 light-years away. Don't worry, it's far too distant to affect us.", pause=0.6)

# ---------- 7 ----------
CH(7, "seven", "HEARING BLACK HOLES COLLIDE", "Hearing black holes collide")
L("Einstein's theory made another prediction: when massive objects accelerate, they send out ripples in spacetime, called gravitational waves.", v={"type": "ligo"})
L("On the fourteenth of September, 2015, two giant detectors in the United States, called LIGO, felt those ripples for the very first time.")
L("They came from two black holes, about 36 and 29 times the mass of the Sun, spiralling together and merging, about 1.3 billion light-years away.")
L("In a fraction of a second, the collision released about three Suns' worth of energy, as gravitational waves.")
L("By the time the waves reached Earth, they stretched and squeezed LIGO's four-kilometre arms by less than a 1,000th of the width of a proton.")
L("The discovery won the Nobel Prize in Physics in 2017. Since then, detectors have recorded hundreds of black hole collisions.", pause=0.6)

# ---------- 8 ----------
CH(8, "eight", "A PICTURE OF THE DARK", "A picture of the dark")
L("Could we ever take a photograph of a black hole? To do it, you'd need a telescope about as big as the Earth.", v={"type": "eht"})
L("So astronomers built one, in a way. The Event Horizon Telescope links radio dishes across the world, from Hawaii to the South Pole, to work together like one giant dish.")
L("In 2019, the team revealed the first image of a black hole, at the centre of a galaxy called M87, about 55 million light-years away.")
L("This black hole, M87*, is about 6.5 billion times the mass of the Sun. The image showed a dark shadow, surrounded by a glowing ring of hot gas, just as Einstein's theory predicted.", pause=0.4)
L("Then, in 2022, the same team revealed the first image of our own black hole, Sagittarius A*.")
L("Even though the two black holes are very different in size, both images looked remarkably similar: a dark centre inside a bright ring.", pause=0.6)

# ---------- 9 ----------
CH(9, "nine", "DO BLACK HOLES LAST FOREVER?", "Do black holes last forever")
L("For a long time, it seemed that black holes could only grow, never shrink. Then, in 1974, Stephen Hawking made a startling prediction.", v={"type": "hawking"})
L("By combining quantum physics with Einstein's gravity, he showed that black holes should give off a very faint glow. Today, it's called Hawking radiation.")
L("This means that over unimaginably long times, black holes should slowly lose energy, and eventually evaporate away.")
L("For a black hole with the mass of the Sun, that would take far, far longer than the 13.8 billion years the universe has existed so far.", pause=0.4)
L("Hawking radiation has never been detected. It's far too faint to see from real black holes.")
L("And it raises a deep puzzle. If a black hole evaporates, what happens to the information about everything that fell in? Physicists are still debating the answer.", pause=0.4)
L("Black holes are where our best theories meet their limits.", v={"type": "recap"})
L("They bend light, slow down time, rip apart stars, and shake spacetime itself. And yet, at the centre of most galaxies, they may also help shape how galaxies grow.")
L("The next time you look up at the night sky, remember: hidden among the stars are millions of black holes, the darkest and strangest objects in the universe.", pause=0.6)

L("If you enjoyed this journey into black holes, please share this video with a friend who loves space, and follow Scienxo for a new science video every day.",
  v={"type": "end", "next": "THE MOON EXPLAINED"})

ep = sys.argv[1] if len(sys.argv) > 1 else "long011"
os.makedirs(ep, exist_ok=True)
json.dump(S, open(f"{ep}/script.json", "w"), indent=1, ensure_ascii=False)
words = sum(len(x["text"].split()) for x in S)
print(len(S), "lines,", words, "spoken words")
