import json
S = []
def L(text, cap=None, v=None, pause=None):
    d = {}
    if v: d["v"] = v
    d["text"] = text
    if cap: d["cap"] = cap
    if pause is not None: d["pause"] = pause
    S.append(d)
def CH(n, words, title):
    nice = {"TWO BROTHERS FROM DAYTON": "Two brothers from Dayton", "KITTY HAWK": "Kitty Hawk", "DECEMBER SEVENTEENTH": "December the seventeenth"}.get(title, title[0] + title[1:].lower())
    L(f"Chapter {words}. {nice}.", v={"type": "chapter", "n": str(n), "t": title}, pause=0.6)

L("Every day, around one hundred thousand airline flights take off around the world. Millions of people cross oceans in a few hours, and most of them never think twice about it.",
  "Every day, around 100,000 airline flights take off around the world. Millions of people cross oceans in a few hours, and most of them never think twice about it.",
  v={"type": "title", "icon": "plane", "t": "THE WRIGHT BROTHERS", "t2": "HOW HUMANS LEARNED TO FLY", "sub": "The full story and the science of flight"})
L("But just over a century ago, flying was a dream that many serious scientists believed was impossible.")
L("Then, on a cold beach in North Carolina, two brothers from Ohio did it. Their first flight lasted just twelve seconds.", "Then, on a cold beach in North Carolina, two brothers from Ohio did it. Their first flight lasted just 12 seconds.")
L("Today on Scienxo, we follow Wilbur and Orville Wright from their bicycle shop to the sky, and we discover the clever science that keeps every airplane in the air.", pause=0.6)

CH(1, "one", "THE DREAM OF FLIGHT")
L("For thousands of years, people watched birds and wished they could join them.", v={"type": "dream"})
L("In ancient China, people built kites more than two thousand years ago. Kites proved that wind could hold something up in the air.", "In ancient China, people built kites more than 2,000 years ago. Kites proved that wind could hold something up in the air.")
L("Many brave inventors tried to copy birds directly. They strapped on feathered wings and flapped their arms. Every attempt failed, sometimes painfully.")
L("Human muscles are simply too weak, compared to our weight, to fly by flapping.", pause=0.4)
L("The big breakthrough came from an English engineer, Sir George Cayley. In seventeen ninety-nine, he sketched a new idea: a machine with a fixed wing.",
  "The big breakthrough came from an English engineer, Sir George Cayley. In 1799, he sketched a new idea: a machine with a fixed wing.", v={"type": "cayley"})
L("Cayley realised that flight could be split into separate jobs. A fixed wing would provide lift. A separate engine would provide thrust to push against drag.")
L("In eighteen fifty-three, one of his full-size gliders carried a person across a small valley in Yorkshire.", "In 1853, one of his full-size gliders carried a person across a small valley in Yorkshire.", pause=0.4)
L("Later, in Germany, Otto Lilienthal became the world's first famous glider pilot. He made around two thousand flights from hills, hanging beneath wings of cloth and willow.",
  "Later, in Germany, Otto Lilienthal became the world's first famous glider pilot. He made around 2,000 flights from hills, hanging beneath wings of cloth and willow.", v={"type": "lilienthal"})
L("Photographs of him soaring through the air were printed around the world, and they inspired a generation of inventors.")
L("But Lilienthal steered by swinging his body, like a hang glider pilot. In eighteen ninety-six, his glider stalled, he fell, and he died the next day.", "But Lilienthal steered by swinging his body, like a hang glider pilot. In 1896, his glider stalled, he fell, and he died the next day.")
L("By the end of the century, inventors understood that flying needed three things.", v={"type": "facts", "head": "THREE PROBLEMS TO SOLVE", "items": ["Wings that make enough lift", "An engine light and strong enough", "A way to control the machine"]})
L("Wings that make enough lift. An engine that is light and powerful enough. And, most difficult of all, a way for the pilot to control the machine in the air.", pause=0.6)

CH(2, "two", "TWO BROTHERS FROM DAYTON")
L("Wilbur Wright was born in eighteen sixty-seven, and his brother Orville in eighteen seventy-one. They grew up in Dayton, Ohio, in a home full of books.",
  "Wilbur Wright was born in 1867, and his brother Orville in 1871. They grew up in Dayton, Ohio, in a home full of books.",
  v={"type": "person", "name": "WILBUR AND ORVILLE WRIGHT", "items": ["Born 1867 and 1871", "Dayton, Ohio", "Printers, then bicycle makers", "No university degrees"]})
L("As boys, their father brought home a small toy helicopter powered by a rubber band. They played with it until it broke, and then they built their own.")
L("As young men, they ran a printing business. Then, during the great bicycle craze of the eighteen nineties, they opened a bicycle shop, where they repaired, sold, and later built their own bicycles.",
  "As young men, they ran a printing business. Then, during the great bicycle craze of the 1890s, they opened a bicycle shop, where they repaired, sold, and later built their own bicycles.")
L("Neither brother had a university degree. But they were skilled mechanics, careful thinkers, and they worked together as a team.", pause=0.4)
L("The bicycle taught them something important. A bicycle is unstable. If you stop balancing, you fall over. Yet a skilled rider controls it easily.", v={"type": "bicycle"})
L("The Wrights believed an airplane would be the same. Instead of trying to build a machine that was perfectly stable on its own, they would give the pilot the power to balance it.")
L("In eighteen ninety-nine, Wilbur wrote to the Smithsonian Institution, asking for everything it had published about flight. He read it all, and he realised that nobody had solved the problem of control.",
  "In 1899, Wilbur wrote to the Smithsonian Institution, asking for everything it had published about flight. He read it all, and he realised that nobody had solved the problem of control.", pause=0.6)

CH(3, "three", "THE SECRET OF CONTROL")
L("An airplane can turn in three different ways. It can tip its nose up or down. This is called pitch.", v={"type": "axes"})
L("It can tilt its wings, one up and one down. This is called roll.")
L("And it can swing its nose left or right, like a car turning. This is called yaw.")
L("A pilot must be able to control all three, at the same time, while moving fast through gusty air.", pause=0.4)
L("Wilbur studied soaring birds, such as buzzards. He noticed that they kept their balance by changing the angle of the tips of their wings.", v={"type": "warping"})
L("One day in the bicycle shop, he was idly twisting a long, thin cardboard box. He saw that the two ends could be twisted in opposite directions.")
L("That gave him the answer. If the wings were twisted the same way, one wing tip would meet the air at a steeper angle and gain more lift, while the other would lose lift. The airplane would roll.")
L("They called this wing warping. It is the ancestor of the ailerons, the moving flaps on the wings of every airplane today.", pause=0.6)

CH(4, "four", "KITTY HAWK")
L("To test their ideas, the brothers needed strong, steady winds and soft ground for landing. The United States Weather Bureau helped them find the perfect spot: Kitty Hawk, on the windy sand dunes of North Carolina.", v={"type": "kittyhawk"})
L("It was remote and hard to reach, but that also meant privacy.")
L("In nineteen hundred, they tested their first glider, flying it mostly as a kite. In nineteen oh one, they returned with a larger glider.", "In 1900, they tested their first glider, flying it mostly as a kite. In 1901, they returned with a larger glider.")
L("The results were disappointing. Their wings produced only about one third of the lift that the published tables predicted.", pause=0.4)
L("On the train home, a frustrated Wilbur reportedly told Orville that people would not fly for fifty years.", v={"type": "facts", "head": "1901: A HARD YEAR", "items": ["Only about 1/3 of the expected lift", "The glider was hard to control", "Published data seemed wrong", "Wilbur: \"Not within 50 years\""]})
L("But instead of giving up, they decided to stop trusting other people's numbers. They would measure everything themselves.", pause=0.6)

CH(5, "five", "THE WIND TUNNEL")
L("In the autumn of nineteen oh one, the brothers built a wooden wind tunnel, about six feet long, with a fan driven by an engine in their shop.", "In the autumn of 1901, the brothers built a wooden wind tunnel, about six feet long, with a fan driven by an engine in their shop.", v={"type": "windtunnel"})
L("Inside it, they placed small model wings made of sheet metal, on clever balances made from bicycle spokes and old hacksaw blades.")
L("They tested somewhere between one and two hundred different wing shapes, changing the curve, the thickness, the angle, and the length.")
L("They discovered that long, narrow wings with a gentle curve worked best. And they built the most accurate tables of lift and drag that existed anywhere in the world.", pause=0.4)
L("In nineteen oh two, they returned to Kitty Hawk with a new glider built on this data. It flew beautifully.", "In 1902, they returned to Kitty Hawk with a new glider built on this data. It flew beautifully.", v={"type": "glider1902"})
L("They added a movable rudder at the back, connected to the wing warping, to stop the glider from slipping into dangerous spins.")
L("They made hundreds of glides that season, some of them more than six hundred feet long. With pitch, roll, and yaw under control, the brothers had built the world's first truly controllable aircraft.",
  "They made hundreds of glides that season, some of them more than 600 feet long. With pitch, roll, and yaw under control, the brothers had built the world's first truly controllable aircraft.", pause=0.6)

CH(6, "six", "ENGINE AND PROPELLERS")
L("Now they needed power. No company could sell them an engine that was light enough and powerful enough, so they built their own.", v={"type": "engine"})
L("Their mechanic, Charlie Taylor, built it in about six weeks. It had four cylinders, an aluminium crankcase, and produced about twelve horsepower. That is less than many small motorcycles today.",
  "Their mechanic, Charlie Taylor, built it in about six weeks. It had four cylinders, an aluminium crankcase, and produced about 12 horsepower. That is less than many small motorcycles today.")
L("The engine turned two propellers using bicycle-style chains. One chain was crossed, so the two propellers spun in opposite directions and their twisting forces cancelled out.", pause=0.4)
L("Propellers were a puzzle too. Ship propellers had been designed mostly by trial and error, and there was no theory for air.", v={"type": "propeller"})
L("The Wrights had a brilliant insight. A propeller is really a wing that spins. Each blade is curved like a wing, but its lift points forward, pulling the airplane through the air.")
L("They worked out the right twist for the blades with pages of calculations. Their two long wooden propellers were remarkably efficient for their time.", pause=0.6)

CH(7, "seven", "DECEMBER SEVENTEENTH")
L("The Wrights were not the only ones racing to fly. Samuel Langley, the head of the Smithsonian, had large government funding to build a powered flying machine called the Aerodrome.", v={"type": "rivals"})
L("In October and again in December of nineteen oh three, the Aerodrome was launched from a boat on the Potomac River. Both times, it crashed straight into the water.", "In October and again in December of 1903, the Aerodrome was launched from a boat on the Potomac River. Both times, it crashed straight into the water.", pause=0.4)
L("At Kitty Hawk, the Wrights tossed a coin to decide who would fly first. Wilbur won. On December fourteenth, he tried, but the Flyer climbed too steeply and stalled, and it landed after about three seconds.",
  "At Kitty Hawk, the Wrights tossed a coin to decide who would fly first. Wilbur won. On December 14th, he tried, but the Flyer climbed too steeply and stalled, and it landed after about three seconds.", v={"type": "bigdate", "d": "DEC 17, 1903", "label": "Kill Devil Hills, near Kitty Hawk"})
L("After repairs, it was Orville's turn. On the morning of December seventeenth, a freezing wind blew at about twenty-seven miles per hour.", "After repairs, it was Orville's turn. On the morning of December 17th, a freezing wind blew at about 27 miles per hour.")
L("At ten thirty-five, Orville lay flat on the lower wing. The engine roared, the Flyer ran along a wooden rail into the wind, and it lifted into the air.", "At 10:35, Orville lay flat on the lower wing. The engine roared, the Flyer ran along a wooden rail into the wind, and it lifted into the air.", v={"type": "flight"})
L("It flew for about twelve seconds and covered one hundred and twenty feet. That is shorter than the wingspan of a jumbo jet.", "It flew for about 12 seconds and covered 120 feet. That is shorter than the wingspan of a jumbo jet.")
L("But for the first time, a powered, heavier-than-air machine carrying a pilot had taken off under its own power, flown under control, and landed safely.")
L("A man from the nearby lifesaving station squeezed the camera's rubber bulb and captured one of the most famous photographs in history.", pause=0.4)
L("The brothers took turns, and they made three more flights that day. Each one was longer than the last.", v={"type": "fourflights"})
L("On the fourth flight, Wilbur flew eight hundred and fifty-two feet in fifty-nine seconds.", "On the fourth flight, Wilbur flew 852 feet in 59 seconds.")
L("Soon afterwards, a strong gust of wind flipped the Flyer over and damaged it. It never flew again. But it had already changed the world.", pause=0.6)

CH(8, "eight", "HOW A PLANE FLIES")
L("So what actually holds an airplane up? Look at a wing from the side. It is curved, and it meets the oncoming air at a small upward angle.", v={"type": "lift"})
L("As the wing moves forward, it turns the air flowing around it downward. Air speeds up over the curved top of the wing, and the pressure there drops.")
L("The higher pressure below pushes up more strongly than the lower pressure above. At the same time, the air thrown downward pushes the wing upward, just as Newton's third law predicts. Both are ways of describing the same force: lift.")
L("Tilt the wing more steeply, and you get more lift. But tilt it too far, and the air can no longer follow the top of the wing. It breaks away, and the lift suddenly drops. This is called a stall.", pause=0.4)
L("Every airplane in flight is a balance of four forces.", v={"type": "forces"})
L("Lift pushes up, and weight pulls down. Thrust from the engine pushes forward, and drag from the air holds the airplane back.")
L("When lift equals weight and thrust equals drag, the airplane cruises smoothly. To climb, speed up, turn, or land, the pilot changes this balance, using exactly the controls the Wright brothers invented.", pause=0.6)

CH(9, "nine", "THE WORLD TAKES OFF")
L("At first, few people believed the Wrights. They kept working quietly in a cow pasture near Dayton.",
  v={"type": "timeline", "head": "THE AGE OF FLIGHT", "items": [["1905", "Flyer III, 39 minutes"], ["1906", "Santos-Dumont, Paris"], ["1908", "Wilbur amazes France"], ["1909", "Blériot crosses the Channel"], ["1969", "Humans land on the Moon"]]})
L("By nineteen oh five, their Flyer Three could bank, turn, and circle, and it stayed in the air for thirty-nine minutes.", "By 1905, their Flyer III could bank, turn, and circle, and it stayed in the air for 39 minutes.")
L("In nineteen oh six, the Brazilian pioneer Alberto Santos-Dumont flew in Paris in front of crowds. Many people in Brazil still honour him as the father of flight.", "In 1906, the Brazilian pioneer Alberto Santos-Dumont flew in Paris in front of crowds. Many people in Brazil still honour him as the father of flight.")
L("Then in nineteen oh eight, Wilbur flew in France. His smooth turns and long, controlled flights amazed the experts who had doubted him.", "Then in 1908, Wilbur flew in France. His smooth turns and long, controlled flights amazed the experts who had doubted him.")
L("Just one year later, Louis Blériot flew across the English Channel. Aviation was racing ahead.", pause=0.4)
L("In nineteen sixty-nine, only sixty-six years after Kitty Hawk, Neil Armstrong carried a piece of fabric and wood from the original Flyer to the Moon.",
  "In 1969, only 66 years after Kitty Hawk, Neil Armstrong carried a piece of fabric and wood from the original Flyer to the Moon.", v={"type": "moonmars"})
L("And in twenty twenty-one, a tiny piece of the Flyer's wing fabric was attached to NASA's Ingenuity helicopter, which made the first powered, controlled flight on another planet, Mars.",
  "And in 2021, a tiny piece of the Flyer's wing fabric was attached to NASA's Ingenuity helicopter, which made the first powered, controlled flight on another planet, Mars.")
L("Its first take-off spot was named Wright Brothers Field.", pause=0.4)
L("Today, about one hundred thousand airline flights take off every day. Every one of them uses the same ideas: curved wings for lift, engines for thrust, and controls for pitch, roll, and yaw.",
  "Today, about 100,000 airline flights take off every day. Every one of them uses the same ideas: curved wings for lift, engines for thrust, and controls for pitch, roll, and yaw.", v={"type": "count", "n": "ABOUT 100,000", "label": "airline flights take off every day"})
L("And it all began with two brothers, a bicycle shop, and twelve unforgettable seconds.", "And it all began with two brothers, a bicycle shop, and 12 unforgettable seconds.", pause=0.6)
L("If you enjoyed this story, please share it with a friend who loves science, and follow Scienxo for a new discovery every day. Tomorrow: how the camera learned to freeze time.", v={"type": "end", "next": "THE CAMERA"})
json.dump(S, open("/home/claude/scienxo/long005/script.json", "w"), indent=1, ensure_ascii=False)
print(len(S), sum(len(x["text"].split()) for x in S))
