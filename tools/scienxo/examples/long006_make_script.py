import json, re
S = []
SAY = {"Nicéphore Niépce": "Nee-say-for Nee-eps", "Niépce": "Nee-eps", "Daguerreotype": "Dah-gair-oh-type", "daguerreotype": "dah-gair-oh-type",
       "Daguerre": "Dah-gair", "Le Gras": "Luh Grah", "Lacock": "Lay-cock", "Boulevard du Temple": "Boo-luh-var doo Tom-pluh",
       "Leica": "Lie-kah", "Lumière": "Loo-mee-air", "CCD": "C C D", "CMOS": "see-moss"}
NUM = [("100 by 100", "one hundred by one hundred")]

def spoken(cap):
    s = cap
    for a, b in SAY.items(): s = s.replace(a, b)
    return s

def L(text, cap=None, v=None, pause=None):
    if cap is None: cap, text = text, None
    d = {}
    if v: d["v"] = v
    d["text"] = spoken(text) if text else spoken(cap)
    if d["text"] != cap: d["cap"] = cap
    if pause is not None: d["pause"] = pause
    S.append(d)

def CH(n, words, title, nice):
    L(f"Chapter {words}. {nice}.", v={"type": "chapter", "n": str(n), "t": title}, pause=0.6)

# ---------- intro ----------
L("Right now, you probably have a camera within arm's reach. With one tap, you can freeze a moment forever, and share it with the world in seconds.",
  v={"type": "title", "icon": "camera", "t": "THE CAMERA", "t2": "FROM DARK ROOMS TO SMARTPHONES", "sub": "The full story and the science of photography"})
L("But for most of human history, there was no way to keep an image. Once the light changed, the picture was gone.")
L("So how did people finally learn to catch light, and keep it?")
L("Today on Scienxo: the story of the camera, from dark rooms and poisonous chemicals to the sensor in your phone, and the science of how every camera works.", pause=0.6)

# ---------- 1 ----------
CH(1, "one", "A ROOM MADE OF DARKNESS", "A room made of darkness")
L("Imagine sitting in a completely dark room on a sunny day. There is just one tiny hole in the wall.", v={"type": "obscura"})
L("Light from outside streams through it, and on the opposite wall a picture appears: trees, buildings, even people walking by, in full colour.")
L("But the picture is upside down, and flipped from left to right.")
L("That is because light travels in straight lines. Light from the top of a tree passes through the hole and continues down to the bottom of the wall, while light from the bottom ends up at the top. The rays cross at the hole.", pause=0.4)
L("People noticed this effect long ago. More than two thousand years ago, the Chinese philosopher Mozi described an upside-down image formed through a small hole.",
  "People noticed this effect long ago. More than 2,000 years ago, the Chinese philosopher Mozi described an upside-down image formed through a small hole.", v={"type": "alhazen"})
L("Around the year one thousand, the Arab scholar Ibn al-Haytham, working in Cairo, studied it carefully. He placed several candles outside a dark room, and each candle made its own spot of light on the wall.",
  "Around the year 1000, the Arab scholar Ibn al-Haytham, working in Cairo, studied it carefully. He placed several candles outside a dark room, and each candle made its own spot of light on the wall.")
L("When he covered one candle, its spot disappeared. Light travels in straight lines, from each object, through the hole. His Book of Optics changed how scientists understood vision.", pause=0.4)
L("By the sixteenth century, people had added a glass lens to the hole. A lens gathers much more light than a pinhole, so the image became brighter and sharper.",
  "By the 16th century, people had added a glass lens to the hole. A lens gathers much more light than a pinhole, so the image became brighter and sharper.", v={"type": "artist"})
L("Later, the camera obscura shrank into a portable wooden box, with a mirror inside that reflected the image up onto a sheet of glass.")
L("Artists used these boxes to trace scenes in perfect perspective. But nobody knew how to keep the picture.", pause=0.6)

# ---------- 2 ----------
CH(2, "two", "CAPTURING LIGHT WITH CHEMISTRY", "Capturing light with chemistry")
L("The answer would come from chemistry. In the early seventeen hundreds, a German professor noticed that a mixture containing silver salts turned dark where sunlight fell on it.",
  "The answer would come from chemistry. In the early 1700s, a German professor noticed that a mixture containing silver salts turned dark where sunlight fell on it.", v={"type": "silver"})
L("Light carries energy. When it strikes certain silver compounds, it breaks them apart, leaving tiny specks of dark, metallic silver behind.")
L("Around eighteen hundred, the English experimenter Thomas Wedgwood used this effect to make silhouettes of leaves on paper and leather coated with silver salts.",
  "Around 1800, the English experimenter Thomas Wedgwood used this effect to make silhouettes of leaves on paper and leather coated with silver salts.", pause=0.4)
L("But there was a big problem. His pictures could not be fixed.",
  v={"type": "facts", "head": "THE BIG PROBLEM", "items": ["The pictures could not be fixed", "More light kept darkening them", "Viewed only briefly by candlelight", "In the end, they turned black"]})
L("Any light kept darkening the silver, so they could only be viewed briefly by candlelight, before turning completely black.", pause=0.6)

# ---------- 3 ----------
CH(3, "three", "THE FIRST PHOTOGRAPH", "The first photograph")
L("The first person to solve this problem was a French inventor named Nicéphore Niépce.",
  v={"type": "person", "name": "NICÉPHORE NIÉPCE", "items": ["Born 1765, France", "Inventor and experimenter", "Created heliography", "Later partnered with Daguerre"]})
L("He wanted to copy images using light alone.")
L("He called his process heliography, which means sun drawing.", pause=0.4)
L("Niépce used a substance called bitumen of Judea, a kind of natural asphalt. He dissolved it and spread a thin layer onto a polished pewter plate.", v={"type": "heliograph"})
L("Where light struck the bitumen, it slowly hardened. Where the plate stayed dark, the bitumen remained soft.")
L("Then he washed the plate with oil of lavender. The soft parts dissolved away, and the hardened parts stayed behind.")
L("What was left was a permanent image that light could no longer destroy.", pause=0.4)
L("Around eighteen twenty-six or eighteen twenty-seven, he placed a plate inside a camera, pointed it out of an upstairs window at his family estate, Le Gras, and waited.",
  "Around 1826 or 1827, he placed a plate inside a camera, pointed it out of an upstairs window at his family estate, Le Gras, and waited.", v={"type": "legras"})
L("The exposure took at least eight hours, and some researchers think it may have taken several days. That may be why sunlight seems to fall on both sides of the buildings.",
  "The exposure took at least 8 hours, and some researchers think it may have taken several days. That may be why sunlight seems to fall on both sides of the buildings.")
L("The result is a blurry view of rooftops, a tower, and a tree. It is the oldest surviving photograph taken with a camera, now kept at the University of Texas at Austin.", pause=0.6)

# ---------- 4 ----------
CH(4, "four", "A MIRROR WITH A MEMORY", "A mirror with a memory")
L("Meanwhile in Paris, Louis Daguerre was a successful artist who painted huge, realistic scenery for a popular show called the Diorama.",
  v={"type": "person", "name": "LOUIS DAGUERRE", "items": ["Born 1787, France", "Painter of theatre scenery", "Created the Diorama show", "Partner of Niépce from 1829"]})
L("He also dreamed of capturing images with light. In eighteen twenty-nine, he and Niépce became partners. Niépce died just four years later, but Daguerre kept working.",
  "He also dreamed of capturing images with light. In 1829, he and Niépce became partners. Niépce died just four years later, but Daguerre kept working.", pause=0.4)
L("His method used a copper plate coated with a thin, mirror-like layer of silver. First, he exposed the silver to iodine fumes, which made it sensitive to light.", v={"type": "dprocess"})
L("Then he placed it in the camera. After a few minutes, there was still no visible picture. But an invisible, hidden image had already formed. This is called a latent image.")
L("Daguerre discovered that warm mercury vapour could make this hidden image appear. Mercury is poisonous, but it worked.")
L("Finally, he washed the plate in a salt solution to fix the image, so it would no longer react to light.", pause=0.4)
L("In January eighteen thirty-nine, the invention was announced in Paris. That August, the French government revealed the details and gave the process to the world.",
  "In January 1839, the invention was announced in Paris. That August, the French government revealed the details and gave the process to the world.",
  v={"type": "bigdate", "d": "1839", "label": "The daguerreotype is announced"})
L("The daguerreotype was born. The American writer Oliver Wendell Holmes later called it a mirror with a memory.", pause=0.4)
L("One of Daguerre's photographs, taken in eighteen thirty-eight, shows a busy street in Paris, the Boulevard du Temple. Yet the street looks empty.",
  "One of Daguerre's photographs, taken in 1838, shows a busy street in Paris, the Boulevard du Temple. Yet the street looks empty.", v={"type": "boulevard"})
L("The exposure lasted several minutes, so moving carriages and walking people left no trace.")
L("But on the pavement, one man stood still long enough to have his boots polished. He is probably the first person ever captured in a photograph.", pause=0.4)
L("Soon, portrait studios opened everywhere. Sitters had to stay perfectly still, often with a hidden metal stand holding their head in place.", v={"type": "portrait"})
L("And each daguerreotype was unique. There was no way to make copies.", pause=0.6)

# ---------- 5 ----------
CH(5, "five", "NEGATIVES AND POSITIVES", "Negatives and positives")
L("In England, a scientist named William Henry Fox Talbot was working on his own method at the same time.",
  v={"type": "person", "name": "WILLIAM HENRY FOX TALBOT", "items": ["Born 1800, England", "Scientist and mathematician", "Home: Lacock Abbey", "Invented the calotype"]})
L("In eighteen thirty-five, he made a small picture of a window at his home, Lacock Abbey. It is the oldest surviving camera negative.",
  "In 1835, he made a small picture of a window at his home, Lacock Abbey. It is the oldest surviving camera negative.", pause=0.4)
L("Talbot used paper soaked in silver salts. In his picture, the bright areas came out dark, and the dark areas came out light. This is a negative.", v={"type": "negpos"})
L("Then came the clever part. By shining light through the negative onto another sheet of sensitive paper, he could flip the tones back again, making a positive print.")
L("And from one negative, he could make as many prints as he liked. His improved process, the calotype, was patented in eighteen forty-one. Negatives and prints became the heart of photography for the next hundred and fifty years.",
  "And from one negative, he could make as many prints as he liked. His improved process, the calotype, was patented in 1841. Negatives and prints became the heart of photography for the next 150 years.", pause=0.6)
# ---------- 6 ----------
CH(6, "six", "A CAMERA FOR EVERYONE", "A camera for everyone")
L("In eighteen fifty-one, Frederick Scott Archer introduced the wet collodion process, using glass plates. Exposures dropped to seconds, but each plate had to be used while still wet.",
  "In 1851, Frederick Scott Archer introduced the wet collodion process, using glass plates. Exposures dropped to seconds, but each plate had to be used while still wet.",
  v={"type": "timeline", "head": "FASTER AND EASIER", "items": [["1851", "Wet collodion glass plates"], ["1871", "Gelatin dry plates"], ["1888", "The Kodak camera"], ["1900", "The $1 Brownie"], ["1925", "The 35 mm Leica"]]})
L("In eighteen seventy-one, Richard Leach Maddox suggested gelatin dry plates, which could be made in advance. Exposures shrank to a fraction of a second.",
  "In 1871, Richard Leach Maddox suggested gelatin dry plates, which could be made in advance. Exposures shrank to a fraction of a second.")
L("Then came George Eastman, a former bank clerk from Rochester, New York. In eighteen eighty-eight, he launched the Kodak camera.",
  "Then came George Eastman, a former bank clerk from Rochester, New York. In 1888, he launched the Kodak camera.")
L("In nineteen hundred, Kodak's Brownie camera cost just one dollar. Even children could now take photographs.",
  "In 1900, Kodak's Brownie camera cost just one dollar. Even children could now take photographs.")
L("And in nineteen twenty-five, the German Leica camera made small thirty-five millimetre film popular, a format that would dominate photography for decades.",
  "And in 1925, the German Leica camera made small 35 mm film popular, a format that would dominate photography for decades.", pause=0.4)
L("The first Kodak was a simple box camera, loaded at the factory with a roll of film for one hundred round pictures. It cost twenty-five dollars.",
  "The first Kodak was a simple box camera, loaded at the factory with a roll of film for 100 round pictures. It cost $25.", v={"type": "kodak"})
L("When the film was finished, you mailed the whole camera back to the company. Kodak printed your photos, reloaded the camera, and sent it back.")
L("The slogan said it all: you press the button, we do the rest. For the first time, anyone could be a photographer.", "The slogan said it all: \"You press the button, we do the rest.\" For the first time, anyone could be a photographer.", pause=0.6)

# ---------- 7 ----------
CH(7, "seven", "THE WORLD IN COLOUR", "The world in colour")
L("Early photographs were black and white, or brown, or silver. Capturing colour was a much harder problem.", v={"type": "rgb"})
L("In eighteen sixty-one, the Scottish physicist James Clerk Maxwell showed how it could be done. The photographer Thomas Sutton took three black and white pictures of a tartan ribbon, through red, green and blue filters.",
  "In 1861, the Scottish physicist James Clerk Maxwell showed how it could be done. The photographer Thomas Sutton took three black-and-white pictures of a tartan ribbon, through red, green and blue filters.")
L("When the three images were projected on top of each other, through the same coloured filters, the ribbon appeared in colour.")
L("This works because our eyes have three kinds of colour-sensing cells. Mix red, green and blue light in the right amounts, and you can make most of the colours we can see. Colour film followed, with Kodachrome arriving in nineteen thirty-five.", "This works because our eyes have three kinds of colour-sensing cells. Mix red, green and blue light in the right amounts, and you can make most of the colours we can see. Colour film followed, with Kodachrome arriving in 1935.", pause=0.6)
# ---------- 8 ----------
CH(8, "eight", "HOW A CAMERA WORKS", "How a camera works")
L("Every camera, from a wooden box to a smartphone, works on the same basic idea: a lens forms an image, and something records it.", v={"type": "lens"})
L("Light slows down when it enters glass, and bends. A curved lens bends the light from each point of a scene so that it meets again at a single point behind the lens.")
L("When those points land exactly on the film or sensor, the picture is sharp. Focusing a camera simply means moving the lens a little closer or further away.", pause=0.4)
L("Inside the lens is the aperture, an adjustable opening made of thin metal blades.", v={"type": "aperture"})
L("A wide aperture lets in lots of light and gives a softly blurred background. A small aperture lets in less light, but keeps more of the scene in focus.")
L("Then there is the shutter. It opens for a set amount of time, from several seconds at night, to one four-thousandth of a second or less, fast enough to freeze a hummingbird's wings.",
  "Then there is the shutter. It opens for a set amount of time, from several seconds at night, to 1/4000 of a second or less, fast enough to freeze a hummingbird's wings.", pause=0.4)
L("If this sounds familiar, it is because your eye works in a similar way.", v={"type": "eye"})
L("The cornea and lens focus the light. The iris, the coloured part of your eye, is your aperture. It gets smaller in bright light and wider in the dark.")
L("And the retina at the back is your sensor. The image formed there is actually upside down, just like in a camera obscura. Your brain turns it the right way up.", pause=0.6)

# ---------- 9 ----------
CH(9, "nine", "GOING DIGITAL", "Going digital")
L("In nineteen sixty-nine, at Bell Labs in the United States, Willard Boyle and George Smith invented the charge-coupled device, or CCD.",
  "In 1969, at Bell Labs in the United States, Willard Boyle and George Smith invented the charge-coupled device, or CCD.", v={"type": "ccd"})
L("It is a chip covered in tiny light-sensitive squares. When particles of light, called photons, hit a square, they knock electrons free.")
L("The brighter the light, the more electrons collect. The chip then reads out the charge from every square, and turns it into a number.")
L("Forty years later, in two thousand and nine, Boyle and Smith shared the Nobel Prize in Physics for this invention.",
  "Forty years later, in 2009, Boyle and Smith shared the Nobel Prize in Physics for this invention.", pause=0.4)
L("In nineteen seventy-five, a young Kodak engineer named Steven Sasson used a CCD to build the first digital camera.",
  "In 1975, a young Kodak engineer named Steven Sasson used a CCD to build the first digital camera.", v={"type": "sasson"})
L("It was about the size of a toaster, and weighed around eight pounds, or three point six kilograms.",
  "It was about the size of a toaster, and weighed around 8 pounds, or 3.6 kilograms.")
L("It captured black and white images of just one hundred by one hundred pixels, ten thousand pixels in total, and it needed twenty-three seconds to record each one onto a cassette tape.",
  "It captured black-and-white images of just 100 by 100 pixels, 10,000 pixels in total, and it needed 23 seconds to record each one onto a cassette tape.")
L("Pictures were viewed on a television screen. It was only a prototype, but the idea would change everything.", pause=0.4)
L("But a sensor only measures brightness, not colour. In nineteen seventy-six, another Kodak scientist, Bryce Bayer, patented a clever solution.",
  "But a sensor only measures brightness, not colour. In 1976, another Kodak scientist, Bryce Bayer, patented a clever solution.", v={"type": "bayer"})
L("He covered the sensor with a mosaic of tiny red, green and blue filters. Half of them are green, because our eyes are most sensitive to green light.")
L("The camera then works out the full colour of every pixel from its neighbours. Almost every digital camera, including the one in your phone, still uses this idea.", pause=0.6)
# ---------- 10 ----------
CH(10, "ten", "CAMERAS TODAY AND BEYOND", "Cameras today and beyond")
L("Around the year two thousand, the first camera phones went on sale in Japan. Today, a phone sensor can have tens of millions of pixels, each about one thousandth of a millimetre wide.", "Around the year 2000, the first camera phones went on sale in Japan. Today, a phone sensor can have tens of millions of pixels, each about one thousandth of a millimetre wide.", v={"type": "phonecam"})
L("Because the lens and sensor are so small, phones use computing power. Press the button, and the phone often captures a quick burst of frames and combines them, reducing noise and recovering detail.")
L("This is called computational photography, and it is why a small phone can take surprisingly good pictures at night.", pause=0.4)
L("Cameras also help us explore. Pill-sized cameras can travel through the human digestive system, taking pictures as they go.", v={"type": "space"})
L("And the James Webb Space Telescope, with its giant golden mirror, uses infrared cameras to photograph galaxies whose light has travelled for more than thirteen billion years.",
  "And the James Webb Space Telescope, with its giant golden mirror, uses infrared cameras to photograph galaxies whose light has travelled for more than 13 billion years.")
L("From a tiny hole in a dark room, to cameras that look back almost to the beginning of time.", pause=0.4)
L("Today, people take around two trillion photographs every year, and almost all of them are taken with phones.",
  "Today, people take around 2 trillion photographs every year, and almost all of them are taken with phones.", v={"type": "count", "n": "2 TRILLION", "label": "photos taken every year"})
L("And every single one still relies on the same simple idea: catching light, and keeping it.", pause=0.6)
L("Thank you for watching Scienxo. If you enjoyed this story, please share it with a friend who loves photography, and follow the channel for a new science video every day.",
  v={"type": "end", "next": "The Refrigerator"})
L("Tomorrow: how we learned to make cold. The story of the refrigerator. See you there!")

json.dump(S, open("/home/claude/scienxo/long006/script.json", "w"), indent=1, ensure_ascii=False)
words = sum(len(d["text"].split()) for d in S)
print("lines", len(S), "words", words)
