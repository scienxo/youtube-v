# Scienxo daily video runbook

Every day Scienxo publishes TWO YouTube videos through Sonap (channel "Scienxo", id `f7a5583e-e2b3-409f-ba44-62a35914b6ee`):

| Video | Format | Length | Publish time |
|---|---|---|---|
| Short | 1080x1920 (9:16), title ends with `#Shorts` | 45–75 s (always 15–90 s) | 8:30 PM Sri Lanka = 15:00 UTC |
| Long video | 1920x1080 (16:9) | MORE than 10 minutes (target 10.5–12 min) | 10:30 PM Sri Lanka = 17:00 UTC |

The topic for each date is in the schedule sheet (Claude Sheet): https://claude.ai/artifact/Er8PWbxFALqYg444seVVG8
(Sheet "Schedule": A Date, B Day, C Time SL, D Time UTC, E Format, F Series, G Title, H Length, I Status. Short and long video for a date are on consecutive rows; the long video goes deeper into the same topic.)

## Quality rules (owner's requirements)
- Proper, clear international English; facts must be accurate (verify dates/names/numbers with web search; present disputed history fairly, e.g. "is often credited", "some historians question").
- Animated vector scenes that illustrate exactly what the narration says (no real-person likenesses: use the generic `bust` silhouette).
- Clear, attractive voice: Kokoro TTS voice `af_heart`, speed 1.0 (0.92 for quotes).
- Closed captions burned into the video (word-by-word highlight), short caption lines.
- Every video asks viewers to share and follow; every video gets its own custom thumbnail (16:9 JPG 1280x720).
- Short description, then the hashtags below (pass them as Sonap `tags`, NOT in the body; Sonap appends them).
- Long-video description includes YouTube chapter timestamps (0:00 Intro, then each chapter).
- Hashtags (exactly these 15): #Scienxo #Science #ScienceFacts #AmazingDiscoveries #LearnSomethingNew #Space #Universe #Technology #ScienceExplained #DidYouKnow #InterestingFacts #MindBlowingFacts #Education #DiscoverScience #ScientificDiscoveries
- Do NOT pass the keyword tag list to Sonap `tags` (it splits them into broken hashtags). Keyword tags are stored on the Sonap channel.

## Setup in a fresh workspace
```bash
cd /home/claude
git clone --depth 1 https://github.com/scienxo/youtube-v
cp -r youtube-v/tools/scienxo /home/claude/scienxo
pip install --break-system-packages -q kokoro-onnx soundfile cairocffi
mkdir -p models && cd models
curl -sSL -o kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -sSL -o voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
```
Fonts used: Anton (headings), Fira Sans (body). Check `fc-list`; if missing, install fonts-firasans / download Anton from Google Fonts GitHub.

## Short (vertical) — engine.py
1. Write `epNNN/script.json`: list of lines `{"scene": "<name>", "text": "<spoken text, numbers in words>", "cap": "<caption text with digits>", "pause": 0.3}`. Last scene must be `"end"` (follow/share card).
2. `python3 tts.py epNNN/script.json epNNN/voice af_heart` → voice.wav + voice.json (line timings).
3. Write `epNNN/scenes.py` with one draw function per scene `f(cr, t, rel, dur)` (see ep001/ep002), plus `SCENES`, `SERIES` ("HOW IT WAS INVENTED #N" or the series name + number), `NEXT` (tomorrow's topic).
   Use `cr.new_path()` before arcs/paths. Avoid unicode symbols missing from fonts (e.g. ♪ — use `note()` from ep002).
4. Check stills: `engine.still(...)`, look at them, fix overlaps.
5. Render: `engine.render('epNNN', SCENES, SERIES, NEXT, 'epNNN/scienxo_epNNN_<slug>.mp4')`.

## Long video (16:9) — long.py (+ scenes_radio.py for extra scene types)
1. Write `longNNN/script.json` (see examples/). Lines may start a visual block with `"v": {...}`; following lines without `v` continue that block and reveal its steps.
   Available block types: title(icon: "radio" or default telephone; t, t2, sub), chapter(n, t), facts(head, items[≤4]), person(name, items), bigdate(d, label), timeline(head, items[[year,label]...5]), count(n,label), end(next),
   telegraph, harmonic, reed, versus, call, diagram, exchange, evolution, emwave, spark, route(a,b,year,dist,q1), titanic, broadcast, radiohow, amfm, tuning, waveuses, deepspace.
   scenes_tyre.py adds: title icon "tyre", bumpy, vulcan, aerial, yard, race, detach, ride(a,b,year,dist), molecules, contact, blackwhite, layers, tread, airless, and a cleaner count (no telephone label). Import scenes_radio before scenes_tyre. ep003/scenes.py has reusable tyre(), wheel_solid(), molecules(), cobbles().
   Pronunciation: Kokoro says "Michelin" wrongly; write "Meesh-lahn" in text and "Michelin" in cap. Check odd names with k.tokenizer.phonemize(word,'en-us').
   Thumbnails: see thumbs_tyre.py (copy and change the lines/pills).
   scenes_bulb.py (light bulb) adds: title icon "bulb", darkness, arc, filament, heatcolor, vacuum, materials, grid, rivals, tungsten, efficiency, led, centennial, and an LED-bulb count. Import it alone after long (it overrides title/count). bulb_parts.py has reusable bulb(heat 0..1 colour ramp), led_bulb(), candle(), gas_lamp(), electrons_on_path(), bust(). Thumbnails: thumbs_bulb.py.
   Pronunciation tips: Nakamura → "Nah-kah-moo-rah", Akasaki → "Ah-kah-sah-kee", Holonyak → "Hollon-yak", Franjo → "Fran-yo", Holborn → "Hoe-burn", Ediswan → "Edi-Swan" (keep real spelling in cap). Say "L E D" in text, "LED" in cap. Anton's "+" glyph is tiny: write "OVER 13 HOURS" not "13+ HOURS".
   scenes_flight.py (airplane / Wright brothers) adds: title icon "plane", dream, cayley, lilienthal, bicycle, axes (pitch/roll/yaw), warping, kittyhawk, windtunnel, glider1902, engine, propeller, rivals, flight, fourflights, lift (airfoil airflow + stall), forces, moonmars, and a globe-with-planes count. Import it alone after long. plane_parts.py has a 3D-projected Wright Flyer `flyer(cr,x,y,s,yaw,pitch,t,warp,roll,nose)`, airfoil_flow(), forces(), jet(), glider_hang(), bird(), bicycle(), dune(), moon(), mars(), helicopter(). Thumbnails: thumbs_flight.py. examples/long005_make_script.py shows writing the script in Python (text + cap helper).
   scenes_camera.py (camera / photography) adds: title icon "camera", obscura, alhazen, artist, silver, heliograph, legras, dprocess, boulevard, portrait, negpos, kodak, rgb, lens, aperture, eye, ccd, sasson, bayer, phonecam, space, and a falling-photos count. Import it alone after long. camera_parts.py has tree(), house(), rooftops() (Niepce's view), obscura_box() (pinhole + crossing rays + inverted image), wood_camera(), tripod(), kodak_box(), sasson_cam(), phone(back_side=True), lens_rays(), aperture(), sensor_grid(bayer=…), photon(), film_strip(), plate() (cased photo), sitter() (generic portrait silhouette), rgb_circles(), candle(), eye_diagram(), hex_mirror(), galaxy(). Thumbnails: thumbs_camera.py. examples/long006_make_script.py auto-applies pronunciations (SAY dict: Niépce → "Nee-eps", Daguerre → "Dah-gair", Lacock → "Lay-cock", Leica → "Lie-kah", CCD → "C C D").
   scenes_fridge.py (refrigerator / cooling) adds: title icon "fridge", spoil, yakhchal, pot, icetrade, icebox, evaporation, cullen, loop, gorrie, absorption, voyage, homefridge, monitortop, leak, freon, ozone, heatflow, pressure, cycle (4-step refrigeration cycle, one line per step), coldchain, recap, and a snowflake count. Import it alone after long. fridge_parts.py has fridge(door, coils, cold), monitor_top(), icebox(), ice_block(), snowflake(), yakhchal() (Persian ice-house cutaway), clay_pot() (evaporative cooling), molecule(), thermometer(), heat_wave(), arrow(), bell_jar()+vac_pump() (Cullen), ship(cargo ice/meat), sea(), truck(), earth(), food icons, and cycle_diagram() (evaporator/compressor/condenser/valve loop with temperature-coloured refrigerant; works in 9:16 and 16:9). Thumbnails: thumbs_fridge.py. examples/long007_make_script.py adds a NUM list that spells out years and numbers for Kokoro (it can misread digits); ~2,080 spoken words gave 12:42.
   scenes_space.py (space / why is space dark, Olbers' paradox) adds: title icon "space" (night sky + stargazer silhouette), scatter (Rayleigh scattering), astro (astronaut + Moon black sky), infinite (lines of sight ending on stars), forest (top-down forest with ray hits), shells, dust (heats and glows), lightspeed, poe, expand, horizon (observable universe circle), lifetime, redshift (stretching colour wave + spectrum bar), webb, early (fog clearing), cmb, horn (horn antenna + hiss), static (old TV), future, recap; it also wraps `timeline` so an intro line before the first item is skipped (len(lines) == items + 1). Import it alone after long. space_parts.py has star(), starfield(), sun(), earth(), moon_ball(), astronaut() (generic suit), tree_top(), photon_ray(), wave(), wl_col() (blue→red→infrared colour ramp), galaxy(), dust_cloud(), horn_antenna(), old_tv(), webb(), spectrum_bar(), cmb_map(), book(title, year), arrow2(), eye(). Thumbnails: thumbs_space.py. examples/long008_make_script.py: ~2,050 spoken words gave 11:52.
   scenes_sun.py (the Sun: core to surface) adds: title icon "sun", scale (109 Earths across), massbar (balance + 99.8% bar + orbits), lighttime (8:20 timer), nebula (cloud collapses to disc + planets), composition (H/He donut), layers (cutaway, v.hi = core|radiative|convective), fusion (plasma, repelling protons, fusion, 4 protons -> helium), emc2, randomwalk (photon zig-zag), convection (cells), granules (zoom box), sunspots (thermometers, magnetic loops, Earth to scale), cycle (11-year graph + differential rotation), eclipse (Moon covers disc, corona appears), coronaheat, flare (+CME), magneto (solar wind, field lines, auroras), probe (generic solar probe), lifecycle (red giant -> planetary nebula -> white dwarf), sunrise; it also wraps timeline like scenes_space. Import it alone after long. sun_parts.py has sun_disc(spots=[(lat, lon, size)], rot= for differential rotation), corona(), sun_cutaway(hi=, labels=), granule_field(), sunspot(), prominence() (looks odd unless placed carefully: avoid), proton(), neutron(), helium(), gamma(), probe(heat=), red_giant(), white_dwarf(), planetary_nebula(), field_lines(), aurora(), thermometer(), nebula_cloud(collapse=), coin(), door(). Thumbnails: thumbs_sun.py. examples/long009_make_script.py: ~2,000 spoken words gave 12:02. Bethe -> "Bay-tuh". Keep the end-card "next" under ~28 characters (longer text runs off the 16:9 end card).
   scenes_venus.py (Venus) adds: title icon "venus", twins, closest, spin, dayyear, retro, sunpath, whyspin, air, clouds, superrotation, hotter, greenhouse, pressure, runaway, deuterium, carbon, lander, volcanoes, craters, vent, cloudlife, phosphine, phases, transit, recap; it also wraps timeline like scenes_space. Import it alone after long. venus_parts.py has venus() (cloud globe, flow= superrotation speed, night=), venus_radar() (orange radar globe), mercury(), phase(f) (lit-fraction disc, also for Moon phases), spin_arrow(clockwise) (spin direction around a globe), landscape() (Venera-style orange sky + rock slabs), lander() (generic Venera-style), orbiter() (generic radar orbiter), volcano(erupt=), gauge(), co2(), droplet(), h_atom(heavy=), submarine(), crater(). Thumbnails: thumbs_venus.py. examples/long010_make_script.py: ~2,010 spoken words gave 12:04. Venera -> "Venaira".
   scenes_blackhole.py (black holes) adds: title icon "blackhole", escape, compress, darkstar (Michell/Laplace busts), warp (spacetime grid + bent light), schwarz, starlife (giant star collapse + supernova), sizes, anatomy (disc / photon sphere / horizon / singularity), nosuck, spaghetti, timewarp, xray (Cygnus X-1 feeding), orbits (stars around Sgr A*), ligo (merging pair + ripples + L detector), eht (Earth-wide telescope + two ring images), hawking, recap; it wraps timeline like scenes_space, and also accepts intro + one line holding the first three items + one line each. Import it alone after long. blackhole_parts.py has black_hole() (shadow, photon ring, Doppler-bright accretion disc, lensed back of the disc), bare_hole(), spacetime_grid() (returns proj(u, v) to place things on the sheet), bent_ray(), clock(), eht_ring(), collapse_star(p), marble(), stretch_body() (spaghettified astronaut), gw_rings(), binary(), jets(), pair(). Thumbnails: thumbs_blackhole.py. examples/long011_make_script.py: ~1,970 spoken words gave 11:51. Schwarzschild -> "Shwarts-shild", Laplace -> "La-plahss", Genzel -> "Gent-sel", LIGO -> "Lie-go", Sagittarius A* -> "Sagittarius A star".
   scenes_moon.py (the Moon: phases, tides, eclipses) adds: title icon "moon", meet, distance, temps, impact (Theia), halflit, orbit (top-down orbit + "what we see" inset; 5 lines: intro/new/first quarter/full/reverse), wheel (8 phases), month (27.3 vs 29.5 days), earthshine, myth, locked, farside, tides, tideclock, springneap, solar, coincidence, lunar, tilt, drift, daylength, wobble, calendar, galileo, footprint, recap; it wraps timeline like scenes_space. Import it alone after long. moon_parts.py has moon(f=lit fraction, lit_right, earthshine, red= eclipse tint), moon_top() (orbit-diagram Moon lit toward the Sun), sun_rays(), tide_earth() (ocean bulges), surface(), lander(), flag(), footprint(), reflector(), telescope(), molten(), person_dot(). Thumbnails: thumbs_moon.py. examples/long012_make_script.py: ~2,016 spoken words gave 11:23. Theia -> "Thee-uh", Chang'e -> "Chahng-uh", Poya -> "Poh-yah". In a scene that draws surface() (black sky), draw the title after it.
   Before the ~10 min long render, dry-run every frame region with L.draw() (every 0.5 s plus each block start) to catch crashes early: a radius animated from 0 (e.g. earth(r*ease(...))) used to crash at a block's first frame; earth() now returns when r <= 0.
   Anton glyph warning: "=" and "×" render tiny in Anton (banners, stamps, title_block); write words or ":" in Anton text and keep symbols for pills (Fira Sans).
   Short series names: the "Space" series uses SERIES = "SPACE #N" (ep008 = SPACE #1 ... ep012 = SPACE #5).
   Length check: ~2,100 spoken words gave 12:52; aim for ~1,850 words to land at 11-12 min.
   Add new topic-specific scene functions in a new `scenes_<topic>.py` that does `L.SCENES.update(...)` (copy the pattern of scenes_radio.py). Each new topic needs a few custom animated scenes that show the science (e.g. a tyre with air molecules, a light bulb filament heating up).
2. Aim for ~1,800–2,000 spoken words, 8–10 chapters. TTS, then check `voice.json` duration is > 600 s. If short, add a facts block and splice it in (see examples/long002_extra.json) or extend the script and re-run TTS.
3. `import scenes_xxx, long as L; L.stills(...)` → check every block; then `L.render('longNNN', 'longNNN/<file>.mp4')` (~6 min).
4. Chapter timestamps: from `L.load()` blocks of type chapter (`int(b['a']+0.2)`).

## Thumbnails
Draw with cairo at 1920x1080 using `long.bg_surface()`, big Anton headline (white + amber), an icon of the topic, coloured pills; save 1280x720 JPG quality 92. Look at it before uploading.

## Upload + schedule
```bash
cd /home/claude/youtube-v
mkdir -p shorts/epNNN videos/longNNN
cp ... ; git add -A; git commit -m "..."; git -c push.negotiate=true push origin HEAD:main   (a --depth 1 clone may be on a detached HEAD: push HEAD:main)
```
Then Sonap: `import_media` with `channel_id` + `github_path` (video and thumbnail), then `schedule_post` with `channel_ids=[Scienxo]`, `scheduled_at` (15:00Z Short / 17:00Z long, on the right date), title, body, `tags` = the 15 hashtags, `media_ids=[video, thumbnail]`.
If a publish time has already passed, use `publish_content` with `publish_now: true` instead.

### Facebook (owner's request, 30 Dec 2026): same videos, same times
Every Short and long video also goes to the Scienxo Facebook page (Sonap channel `11709ed6-964e-485a-91ca-492b0f01a561`, never any other page) at the SAME time as YouTube: the Short at 15:00Z (Facebook makes it a reel), the long video at 17:00Z (a post).
`import_media` with that `channel_id` + the video's `github_path` (video only, no thumbnail), then `schedule_post` with `channel_ids=[FB id]`, same `scheduled_at`, title = YouTube title without " #Shorts", body = the YouTube description with the 15 hashtags at the end of the body (no `tags`), `media_ids=[video]`. Drop any "Tomorrow: ..." line. If the time has passed, `publish_content` with `publish_now: true` and `github_path`.
All 20 videos up to ep010/long010 are already on the Facebook page.

## Update the sheet
Set column I to "Scheduled" (or "Published") and column H to the real length for the rows you made.
Also copy new tools/scenes back into `tools/scienxo/` and push, so the next run can reuse them.
