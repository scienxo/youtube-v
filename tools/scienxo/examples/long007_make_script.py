"""Long #7: The Refrigerator: The Science of Making Cold. Writes long007/script.json."""
import json, os
S = []
SAY = {"yakhchals": "yakh-chahls", "yakhchal": "yakh-chahl", "Carré": "Kah-ray", "Linde": "Lin-duh", "Szilard": "Zil-ard",
       "Dunedin": "Duh-nee-din", "CFCs": "C F Cs", "CFC": "C F C", "HFCs": "H F Cs", "°C": " degrees Celsius"}

NUM = [("mid-1700s", "mid seventeen hundreds"), ("1806", "eighteen oh six"), ("1783", "seventeen eighty-three"), ("1805", "eighteen oh five"), ("1834", "eighteen thirty-four"),
       ("1851", "eighteen fifty-one"), ("1850s", "eighteen fifties"), ("1859", "eighteen fifty-nine"), ("1870s", "eighteen seventies"),
       ("1877", "eighteen seventy-seven"), ("1882", "eighteen eighty-two"), ("early 1900s", "early nineteen hundreds"), ("1910s", "nineteen tens"),
       ("1927", "nineteen twenty-seven"), ("525 dollars", "five hundred and twenty-five dollars"), ("1950s", "nineteen fifties"),
       ("1930", "nineteen thirty"), ("1974", "nineteen seventy-four"), ("1985", "nineteen eighty-five"), ("1987", "nineteen eighty-seven"),
       ("2016", "twenty sixteen"), ("2,000", "two thousand"), ("-12 °C", "minus twelve degrees Celsius"), ("70 °C", "seventy degrees Celsius"),
       ("4 °C", "four degrees Celsius"), ("-18 °C", "minus eighteen degrees Celsius"), ("5.4 billion", "five point four billion"), ("12%", "twelve percent")]

def spoken(cap):
    s = cap
    for a, b in NUM: s = s.replace(a, b)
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
L("Open your fridge, and a breath of cold air spills out. Inside, milk stays fresh for days, and ice cream stays frozen solid, even on the hottest day of the year.",
  v={"type": "title", "icon": "fridge", "t": "THE REFRIGERATOR", "t2": "THE SCIENCE OF MAKING COLD", "sub": "The full story and how every fridge works"})
L("It feels completely ordinary. But making cold whenever we want is one of the cleverest tricks humans ever learned.")
L("And here is the surprising part: your fridge does not create cold at all. It moves heat, from inside the box to the outside.")
L("Today on Scienxo: how people kept food cool before machines, who invented artificial cold, and the science that makes every refrigerator work.", pause=0.6)

# ---------- 1 ----------
CH(1, "one", "LIFE BEFORE THE FRIDGE", "Life before the fridge")
L("For most of history, food was a race against time. Warm food spoils quickly, because bacteria and mould grow fastest when it is warm.", v={"type": "spoil"})
L("Meat, milk and fish could go bad in a day or two. So people salted, dried, smoked and pickled their food to make it last.", pause=0.4)
L("But some people found a way to store cold itself. More than two thousand years ago, people in ancient Persia built yakhchals: huge domed ice houses in the desert.",
  "But some people found a way to store cold itself. More than 2,000 years ago, people in ancient Persia built yakhchals: huge domed ice houses in the desert.", v={"type": "yakhchal"})
L("In winter, water was led into shallow pools, where it froze on cold nights. The ice was cut into blocks and stored in a deep pit, beneath thick walls of mud brick.")
L("Those thick walls kept the summer heat out, so the ice could last for months.")
L("In Europe, rich estates had ice houses too, packed with ice from frozen lakes and covered with straw or sawdust to slow the melting.", pause=0.4)
L("And in hot, dry places, people used another trick: evaporation. Water seeps through a porous clay pot, evaporates from its surface, and carries heat away with it.", v={"type": "pot"})
L("It is the same reason you feel cold when you step out of a swimming pool. Remember this idea. It is the secret behind every modern fridge.", pause=0.6)

# ---------- 2 ----------
CH(2, "two", "THE ICE KING", "The Ice King")
L("In 1806, a young businessman from Boston named Frederic Tudor had a bold idea.", "In 1806, a young businessman from Boston named Frederic Tudor had a bold idea.",
  v={"type": "person", "name": "FREDERIC TUDOR", "items": ["Born 1783, Boston, USA", "Began shipping ice in 1806", "Known as \"the Ice King\"", "Built a worldwide ice trade"]})
L("Every winter, the frozen ponds of New England were full of free ice. Why not sell it to people in hot countries?", pause=0.4)
L("His first shipment sailed to the Caribbean island of Martinique. Many people thought the idea was ridiculous, and the early voyages lost money, as much of the ice melted on the way.", v={"type": "icetrade"})
L("But Tudor kept improving. He packed the ice in sawdust, built insulated ice houses at each port, and sold ice cut into neat blocks that stacked tightly together.")
L("Within a few decades, ice from Massachusetts was being shipped to the Caribbean, to the southern United States, and even as far as India.", pause=0.4)
L("At home, people kept food in an icebox: a wooden cabinet lined with metal and insulation. A block of ice sat at the top. Cold air sinks, so it flowed down over the food.", v={"type": "icebox"})
L("An iceman delivered fresh blocks every few days. But natural ice depended on cold winters, and it was not always clean. The world needed a way to make cold artificially.", pause=0.6)

# ---------- 3 ----------
CH(3, "three", "MAKING COLD FROM NOTHING", "Making cold from nothing")
L("To understand how, let's go back to that swimming pool. In a liquid, molecules are always moving and bumping into each other.", v={"type": "evaporation"})
L("The fastest molecules at the surface can escape into the air. When they leave, they take energy with them, so the liquid left behind gets colder.")
L("Some liquids evaporate much more easily than water. When they evaporate quickly, they can soak up a lot of heat.", pause=0.4)
L("In the mid-1700s, the Scottish professor William Cullen tried an experiment. He put a container of ether, a liquid that evaporates very easily, under a vacuum pump.",
  "In the mid-1700s, the Scottish professor William Cullen tried an experiment. He put a container of ether, a liquid that evaporates very easily, under a vacuum pump.", v={"type": "cullen"})
L("As the pump lowered the pressure, the ether boiled rapidly, pulling heat from its surroundings. A little ice even formed.")
L("It was the first known demonstration of artificial refrigeration. But Cullen never turned it into a practical machine. The ether simply escaped and was lost.", pause=0.4)
L("The solution was to capture the vapour and use it again. In 1805, the American inventor Oliver Evans described a closed cycle that would do exactly that, but he never built it.", v={"type": "loop"})
L("In 1834, Jacob Perkins, an American inventor living in London, patented a working machine based on this idea.")
L("A pump compressed the vapour until it turned back into a liquid, and the liquid evaporated again to make cold, over and over, in a sealed loop. This vapour compression cycle is still used in almost every fridge today.", pause=0.6)

# ---------- 4 ----------
CH(4, "four", "THE ICE MACHINES", "The ice machines")
L("In the hot, humid town of Apalachicola, Florida, a doctor named John Gorrie was worried about his patients, who were suffering from fevers such as yellow fever.", v={"type": "gorrie"})
L("He believed cooler air would help them recover. So he built a machine that compressed air and then let it expand. Expanding air gets cold, and his machine could make ice.")
L("He received a United States patent in 1851. Sadly, he could not find investors, and he died a few years later, before his invention could succeed.", pause=0.4)
L("In Australia, a Scottish-born newspaper printer named James Harrison noticed something odd. When he cleaned metal type with ether, the metal became very cold.",
  v={"type": "person", "name": "JAMES HARRISON", "items": ["Scottish-born, lived in Australia", "Printer and newspaper owner", "Built ether ice machines, 1850s", "Cooled breweries and meat works"]})
L("In the 1850s, he built large ice-making machines that used ether, and breweries and meat works soon used his designs.", pause=0.4)
L("In France, Ferdinand Carré took a different path. In 1859, he built a machine that used ammonia dissolved in water, and used heat instead of a pump to drive the cycle. This is called absorption refrigeration.", v={"type": "absorption"})
L("Then came the German engineer Carl von Linde. In the 1870s, he designed efficient, reliable compression machines, first using methyl ether, and then ammonia.",
  v={"type": "person", "name": "CARL VON LINDE", "items": ["German engineer, born 1842", "Efficient compression machines", "Switched to ammonia in 1876", "Breweries brewed all year"]})
L("Brewers loved them. Beer needs cool, steady temperatures, and now breweries could make it all year round, whatever the weather.", pause=0.6)

# ---------- 5 ----------
CH(5, "five", "FROZEN ACROSS THE OCEAN", "Frozen across the ocean")
L("Refrigeration was about to change what the world ate. Countries like Argentina, Australia and New Zealand had huge numbers of sheep and cattle, but no way to get the meat to hungry cities in Europe.", v={"type": "voyage"})
L("In 1877, French ships fitted with refrigeration machines began carrying frozen meat from South America to France.")
L("Then, in 1882, the sailing ship Dunedin left New Zealand carrying thousands of frozen sheep carcasses.")
L("Its refrigeration machine ran for the whole voyage, which lasted more than three months. When it reached London, the meat was in excellent condition.")
L("It was the start of a global trade in frozen and chilled food. The modern cold chain was born.", pause=0.6)

# ---------- 6 ----------
CH(6, "six", "THE FRIDGE COMES HOME", "The fridge comes home")
L("In the early 1900s, small electric motors made it possible to bring a refrigerator into the kitchen.", v={"type": "homefridge"})
L("Early home fridges were expensive and noisy. Some had their machinery in the basement, with pipes running up to the cabinet.")
L("Brands like Kelvinator and Frigidaire began selling electric fridges in the late 1910s.", pause=0.4)
L("In 1927, General Electric launched the Monitor Top. Its whole machine was sealed inside a round housing on top of the cabinet. It was reliable, and it became one of the first widely popular electric fridges.", v={"type": "monitortop"})
L("At first it cost around 525 dollars, a lot of money at the time. But prices fell, and by the 1950s, most homes in the United States had a fridge.", pause=0.4)
L("There was a dark side, though. Early fridges used gases like ammonia, sulphur dioxide and methyl chloride. They worked well, but they were toxic, and some could burn.", v={"type": "leak"})
L("A leaking fridge could be deadly. After reading about a family in Berlin killed by a leak, Albert Einstein and the physicist Leo Szilard designed a fridge with no moving parts, and patented it in 1930.", pause=0.6)

# ---------- 7 ----------
CH(7, "seven", "THE MIRACLE GAS", "The miracle gas")
L("The industry needed a safer refrigerant. In 1930, chemist Thomas Midgley and his team introduced a new family of chemicals called chlorofluorocarbons, or CFCs.", v={"type": "freon"})
L("CFCs, sold under the name Freon, were not toxic and did not burn. Midgley famously breathed in the gas and then blew out a candle with it, to show how safe it was.")
L("Freon made fridges and air conditioners safe for every home. It seemed like the perfect solution.", pause=0.4)
L("But in 1974, the chemists Mario Molina and Sherwood Rowland warned that CFCs drifting high into the atmosphere could destroy ozone.", v={"type": "ozone"})
L("The ozone layer protects life on Earth from the Sun's harmful ultraviolet light. Ultraviolet light breaks CFC molecules apart and releases chlorine, and a single chlorine atom can destroy thousands of ozone molecules.")
L("In 1985, scientists reported a huge seasonal hole in the ozone layer over Antarctica.", pause=0.4)
L("The world acted.", v={"type": "timeline", "head": "SAVING THE OZONE LAYER", "items": [["1930", "Freon (CFCs) introduced"], ["1974", "Ozone warning"], ["1985", "Ozone hole found"], ["1987", "Montreal Protocol"], ["2016", "Kigali Amendment"]]})
L("Scientists sounded the alarm in 1974, and the ozone hole was discovered in 1985.")
L("In 1987, the Montreal Protocol began phasing out CFCs, and the ozone layer is now slowly healing.")
L("In 2016, the Kigali Amendment began cutting HFCs as well. They replaced CFCs, but they are powerful greenhouse gases. Many modern fridges now use isobutane, which is much kinder to the climate.", pause=0.6)

# ---------- 8 ----------
CH(8, "eight", "HOW A FRIDGE WORKS", "How a fridge works")
L("So how does a modern fridge actually work? Start with one simple rule: on its own, heat always flows from something warm to something colder.", v={"type": "heatflow"})
L("To keep the inside of a fridge cold, we must push heat the other way: out of the cold box, into the warmer kitchen. That takes energy, and that is the job of the machinery.", pause=0.4)
L("The key is a liquid called a refrigerant, which boils at a very low temperature. Isobutane, for example, boils at about minus twelve degrees Celsius at normal air pressure.",
  "The key is a liquid called a refrigerant, which boils at a very low temperature. Isobutane, for example, boils at about -12 °C at normal air pressure.", v={"type": "pressure"})
L("And the boiling point of any liquid depends on pressure. Lower the pressure, and it boils at a lower temperature. Raise the pressure, and it can stay liquid even when it is hot.")
L("That is why, on top of Mount Everest, water boils at only about seventy degrees Celsius.", "That is why, on top of Mount Everest, water boils at only about 70 °C.", pause=0.4)
L("Now let's follow the refrigerant around the loop. Step one: inside the fridge, it flows through the evaporator at low pressure. It boils, and soaks up heat from the food and the air.", v={"type": "cycle"})
L("Step two: the compressor, usually at the bottom of the back, squeezes this gas. Its pressure and temperature rise, so now it is hotter than your kitchen.")
L("Step three: the hot gas flows through the condenser coils on the back or sides of the fridge. It gives its heat to the room, and condenses back into a liquid.")
L("Step four: the liquid passes through a narrow tube or valve, where its pressure suddenly drops. It becomes very cold, and flows back into the evaporator to start again.")
L("Round and round it goes, carrying heat out of the box, like a bucket bailing water out of a boat.", pause=0.4)
L("That is why the back of a fridge feels warm: that warmth came from your food.",
  v={"type": "facts", "head": "FRIDGE FACTS", "items": ["The warm back: heat from your food", "An open fridge warms the kitchen", "Fridge 4 °C or less, freezer -18 °C", "Air conditioners use the same cycle"]})
L("And leaving the door open will never cool your kitchen. The fridge just moves heat around in a circle, and its motor adds even more heat.")
L("Food safety experts recommend keeping a fridge at about four degrees Celsius or below, and a freezer at minus eighteen. At those temperatures, bacteria grow very slowly, or stop growing.",
  "Food safety experts recommend keeping a fridge at about 4 °C or below, and a freezer at -18 °C. At those temperatures, bacteria grow very slowly, or stop growing.")
L("And the very same cycle runs your air conditioner, and the heat pumps that warm homes in winter. They are all machines for moving heat.", pause=0.6)

# ---------- 9 ----------
CH(9, "nine", "A COOLER WORLD", "A cooler world")
L("Today, refrigeration is everywhere. Cold chains carry food from farms to supermarkets in refrigerated trucks, ships and warehouses.", v={"type": "coldchain"})
L("They keep vaccines and medicines safe, and they let farmers, fishermen and shops sell fresh food far from where it was produced.", pause=0.4)
L("The International Institute of Refrigeration estimates that about five point four billion refrigeration, air conditioning and heat pump systems are in use around the world.",
  "The International Institute of Refrigeration estimates that about 5.4 billion refrigeration, air-conditioning and heat pump systems are in use around the world.",
  v={"type": "count", "n": "5.4 BILLION", "label": "cooling systems in use worldwide (IIR estimate)"})
L("Together, they use around a fifth of the world's electricity. Yet about twelve percent of the world's food is still lost because there is not enough cold storage.",
  "Together, they use around a fifth of the world's electricity. Yet about 12% of the world's food is still lost because there is not enough cold storage.")
L("That is why engineers are building fridges that use less energy and cleaner refrigerants, and even solar-powered fridges for places with no electricity grid.", pause=0.4)
L("So the next time you open your fridge, remember the long journey behind it: Persian ice houses, ships full of ice, a professor with a vacuum pump, and a clever loop that moves heat out of the box.",
  v={"type": "recap"})
L("Not bad for a box in the kitchen.", pause=0.6)
L("If you enjoyed this story, please share it with a friend who loves science, and follow Scienxo for a new video every day. Tomorrow: why is space dark at night?",
  v={"type": "end", "next": "Why Is Space Dark?"})

os.makedirs("long007", exist_ok=True)
json.dump(S, open("long007/script.json", "w"), indent=1, ensure_ascii=False)
words = sum(len(d["text"].split()) for d in S)
print("lines", len(S), "words", words)
