# Per Annum Sound: feature guide

Everything the app does, from the listener's side. Written at v0.139 (2026-12-03). For how it's built, see [CODE.md](CODE.md).

| Field | Value |
|---|---|
| Live site | https://10skis.github.io/per-annum-sound/ |
| Stations | 135: NTS's two live channels and its Infinite Mixtapes, plus radio from around the world |
| Devices | Mac (desktop layout from 960 px), iPhone and other phones (installable to the Home Screen) |
| Your data | Kept on each device; carried between devices by a sync link |

## Playing

| Control | Desktop | Phone |
|---|---|---|
| Play and stop | PLAY/STOP key, Space, or click the dial | PLAY/STOP key, or tap the tuner readout |
| Next and previous station | ◀ ▶ keys, arrow keys, scroll over the dial, drag the dial round (one station per 24°, plays on release) | ◀ ▶, swipe the tuner, swipe the art left or right |
| Tape tuner | Drag or two-finger swipe the tape under the dial; tap a tick to tune there | The same, under the tuner |
| Random station | Shuffle key or R (favorites only while the board shows favorites) | Shuffle key |
| Volume | Drag the bar, or two-finger swipe right for louder | The phone's own volume buttons (pages can't set it on iPhone) |
| Lock screen and headphones | — | Play, pause, next and previous, with title and artwork |

While a station connects, the line under the title blinks TUNING. A stream that hasn't started in 15 s says NO SIGNAL · OFF AIR OR UNREACHABLE, with NEXT STATION ▶ to move on in one tap. A stream that drops or goes silent while playing reconnects by itself (SIGNAL LOST · RECONNECTING, up to four tries, at once when the network comes back), then says LOST THE SIGNAL if it can't. Phones tick under your thumb as the tuner passes each station.

Stopping powers the console down: the panels dim smoothly and PLAY breathes on standby. Starting warms everything back up in a sweep.

### Presets and favorites

| Feature | How |
|---|---|
| Presets | Twelve slots, six on show; swipe or scroll for 7-12. Tap plays; hold, or tap an empty slot, saves the current station. Keys 1-9, 0, -, = play; Shift with the key saves |
| Favorites | The heart on each board row, or F. Saving a preset hearts it too |
| Favorites only | The heart beside the search field shows only hearted stations |

### Sleep timer

ZZ in the header (or S), while playing: 15, 30, 60, 90 minutes, off. The header counts down and the last minute shows as a warning. Where the device allows, the last 10 seconds fade out.

## Now playing

| Part | What it shows |
|---|---|
| Title line | Station, then the show or track, scrolling when long. Tap to hold the scroll |
| Second line | The show's subtitle or the station's group; TUNING and NO SIGNAL here too |
| Art | Cover art as an amber halftone, a station logo, or for stations without either, a sigil: dotted rings with the city code and name over a dot map of the land round the city, that bloom out when a station starts and keep growing outward from the middle while it plays, dressed in the genre's look (Ambient's breathe instead and shed mist). Every so often a ripple or sweep runs through the dots. Hold the art to still its motion; tap it on a phone (or click the sigil's city code) for About |
| Detail (desktop) | Up to five genre tags, a scrolling description, and NTS show progress with time left |
| Track line (phone) | The current track, with a heart to keep it |

Live track or show information comes from NTS, KEXP, and stations on Airtime, radio.co and Radiocult.

### The signal panel

Every station gets the same stack under the description; sections that don't fit drop off whole from the bottom.

| Section | What it shows |
|---|---|
| Up next | NTS live: the next four shows on a timeline with a needle at now, and +CAL to download a calendar reminder (an .ics with a 5-minute alert) |
| Recently on | Stations with track feeds: the last six tracks, scrolling when they don't fit |
| Day and night | A 24-hour strip in the station's local time, lit for daylight, with "SUNSET IN 3H 12M"; MIDNIGHT SUN or POLAR NIGHT near the poles |
| Nearby and similar | Other stations in the same city, or the nearest ones with their distance. Tap to play |
| Your listening | Total time, sessions and last visit, or FIRST TIME HERE |

### Tracks and the crate

Click a track (in the recent row, or the one playing in About) for BANDCAMP, DISCOGS and APPLE MUSIC searches, and ♡ CRATE to keep it. The crate lives in your year card.

### About

Click the line under the title, the description, or press A. It shows the station's group, city, founding year, local time, distance from New York, profile, notable acts, what's playing, your listening and a site link. The share button copies a link that opens the app on this station (`#st=`), or uses the share sheet on phones.

### Your year

Click the brand (or Y): time listened, stations, cities and days this year; your top five stations and cities; the hour you listen most; the crate, with COPY LIST and SAVE AS TEXT. Switch years once there is more than one. It includes other devices brought in by a sync link.

## The board

| Feature | How |
|---|---|
| Groups | NTS Live and Infinite Mixtapes, then radio by sound: Community, Jazz soul and global, Indie and folk, Electronic, Oldies and classical, Talk. Collapsible; the open state is remembered. Rows are numbered in dial order |
| Search | The field at the end of the recently played row, or /. Every word must match a station's name, city, place, code, genre, group, "NTS" or what's on now. Enter plays the first match, Esc clears |
| Sort and filter | The filter key: sort by GROUP, GENRE, PLACE, A–Z, RECENT or TIME (what time of day it is at each station); show ALL or FAVORITES |
| Recently played | A slow ticker above the columns. Hover pauses it and lights the row; click plays |
| NTS schedule | Under NTS Live: click a show to play its channel, +CAL for a reminder |
| Layout | Three columns from 1280 px, two from 960 px, one on phones |

### Moving your data between devices

COPY LINK (in the filter panel) packs your hearts, presets, crate and listening into one link; PASTE LINK, or opening the link on the other device, asks before loading it.

The app asks the browser to keep its storage, so your data isn't cleared to save space. About once a month, if you have hearts or a crate and haven't backed up in 30 days, a line under the title offers COPY LINK (LATER asks again in a week).

## The look

### Display modes

The header key (LUN, ECL or SOL) opens the display panel. Changes cross-fade.

| Setting | Choices |
|---|---|
| Mode | LUNAR (amber on black), ECLIPSE (a painted chassis with cream lettering), SOLAR (Solarized light). T cycles |
| Tint | Lunar BLACK / GRAPHITE / GREY; Eclipse GREY / GREEN / BLUE / VIOLET / RED; Solar COOL / CREAM / WARM |
| Colour | Amber to phosphor green |
| Brightness | 40 to 140. [ and ] step it |
| Station themes | SPECIAL, WEATHER, CITY and GENRE, each on or off (X toggles all) |
| Backdrop | ON or OFF (desktop) |

Settings are kept per mode. Warnings (offline, no signal, the sleep timer's last minute) are blue with a thin yellow outline.

### Level and spectrum displays

Click a display or its name to step to the next; each remembers its choice.

| Panel | Displays |
|---|---|
| Level (under the art on desktop; swipe to it beside Spectrum on phones) | Trace, Meter, Needle, Goniometer, Loudness, Phosphor, Fluid, Reels |
| Two spectrum screens | Spectrum, Waterfall, Scope, VU, Polar, Mirror, Ridges, Glyph Rain, Lissajous, Starfield, Tunnel, Spectrogram (V steps the first) |

The web app's levels are simulated (labelled SIM); the server version can show real ones (LIVE). Stopped, the screens rest on a flat line with NO CARRIER.

### Backdrop

On a wide screen, unless a station's scene is showing, the space either side of the console holds a faint dot grid and a globe, with the station's latitude lit, rings rippling out with the music, the dial's scale on the right and the station's 24 hours on the left. Tuning sends out a pulse.

## The map

Four keys over the map (LOCAL, a continent, TERRA, GALAXY), or M to step through every range. Your choice is remembered; the cursor is a crosshair in every range.

| Range | What it shows |
|---|---|
| LOCAL | The current station's city as a street map from OpenStreetMap: roads, rivers, coast, water and parks. Every station city has one |
| Continents | One key shows the continent; tap it for a list of USA, EUROPE, ASIA, AFRICA, LATIN AMERICA and OCEANIA. A continent view follows the station you tune to. Land, borders, state and province lines, rivers and lakes (wide screens; phones get plain dots) |
| TERRA | The world, drifting slowly; tap the European or North American cluster to zoom to that range |
| GALAXY | The whole collection as a turning barred spiral: NTS round the core, one arm per group. Tap a star to play |

Hover a city to see its code and station count; click it to list its stations underneath. Click empty map to zoom in, again to zoom out; drag or scroll to move. Under the pointer the map's dots spread a little, like paper under a loupe, and a beat now and then pushes a ripple through them.

## Station themes and scenes

With station themes on, a station can dress the whole page while it's tuned. Your own mode comes back when you tune away.

| Kind | What happens |
|---|---|
| Special | Christmas Vinyl HD: snow, a garland, a tree, snowman, terrier and robin, Santa across the map; a North Pole village on narrow screens. Nightride FM: a striped sun over a neon grid. Ambient Sleeping Pill: star trails, tonight's real moon phase, mist. Yumi Co. Radio: 80s city-pop Tokyo with an expressway and a drifting coupe. Irie FM: the sun on Jamaica's real arc, big palms. 93.7 The Fan: Pittsburgh in black and gold, stadium light rigs, a crowd waving Terrible Towels, a gold ticker. The Infinite Mixtapes take the scene of their sound; Poolside and The Pit have their own, and NTS's seasonal Xmas Crackers takes Christmas Vinyl's |
| Genre | Electronic: a light rig, haze and lasers, busiest late at night local time. Hip-hop: street furniture over the city. Ambient: aurora over still water. Jazz smoke, indie fireflies, classical dust. Each genre also has its own palette and dot style |
| Weather | Live weather where the station is: rain, drizzle, snow, storms, fog, clouds, stars. A colour wash tints the page, and wide screens show "LONDON · RAIN · 11°C" |

## The city

Every station with a real place gets its city on the horizon (the CITY key turns it off), in the margins either side of the console, or as a band along the bottom of the now-playing panel on narrow screens and phones.

| Part | What it does |
|---|---|
| Skyline | 81 drawn cities with their real landmarks, from the Eiffel Tower to Pittsburgh's Three Sisters, with hills and mountains drawn as terrain. A city with no plan grows a skyline from its name |
| Landmark names | Hover a landmark, or tap the band on a phone |
| Time of day | Windows light with local time, a few blinking to the music; aviation lights after dark; a plane now and then |
| Moving things | Trams roll between stops and spark at night, boats bob and drift, Havana's classic car drives in and parks, palms lean with the live wind |
| Lights | Lighthouse beams sweep after dusk, Nashville's and Memphis' guitars glow as neon, oil rigs and gas flares flicker, smoke drifts from tipis and yurts |
| City life | Among others: the Eiffel Tower's searchlight and hourly sparkle, Berlin's U1 over the Oberbaum Bridge, Pittsburgh's incline and fountain, Tbilisi's cable car |
| Austin's year | The moonlight tower glows every night; it's the Zilker Holiday Tree in December; grackles wheel in at winter dusk; bats pour from the Congress Avenue Bridge March to October |

### Holidays and seasons

Each city keeps its own holidays, by its own local date and time.

| Holiday | Where and how |
|---|---|
| New Year | Fireworks at each city's own midnight, from its landmarks (Sydney's Harbour Bridge, the London Eye, the Space Needle). Tokyo rings temple bells instead; Bologna burns the Vecchione; Kyiv has none under martial law |
| Christmas | Lights along the rooflines, strings over the streets, trees (Rockefeller Center, Prague's Old Town, Rio's floating tree); Bethlehem a modest tree and star; New Orleans' levee bonfires |
| US holidays | July 4th fireworks, Halloween jack-o'-lanterns, Thanksgiving's lit windows, Macy's balloons in New York, Detroit's parade, Pittsburgh's Light Up Night |
| Lunar New Year | Lanterns and fireworks; biggest in Hong Kong and Hanoi (Tết), medium in Bangkok, Sydney, Melbourne, Vancouver and Auckland, a small showing in New York, LA, Berkeley, Seattle, Honolulu, London, Toronto and Birmingham |
| Regional | Toronto's Caribbean Carnival, Nuit Blanche and Cavalcade of Lights, Ibiza's Sant Joan bonfires and Sant Ciriac fireworks, Birmingham's Frankfurt Christmas Market, Mardi Gras and the Courir, Carnival in Rio, Día de Muertos, Día de las Velitas, Diwali, Loy Krathong, Songkran, Ramadan lights between Istanbul's minarets, Oktoberfest's wheel, Bonfire Night, Bastille Day, the Fête des Lumières, Berlin's Festival of Lights, Vivid Sydney, Matariki, Nauryz, national days, Havana's 9 pm cannon |
| Seasons | Tokyo's cherry blossom, the aurora over Anchorage and Sitka |

## Keys

| Key | Action |
|---|---|
| Space | Play or stop |
| ◀ ▶ | Previous or next station |
| 1-9, 0, -, = | Play preset 1-12 (Shift saves) |
| S | Sleep timer |
| R | Random station |
| F | Heart the station |
| A | About |
| Y | Your year |
| T | Display mode |
| [ ] | Brightness |
| X | Station themes on or off |
| V | Next spectrum display |
| M | Next map range |
| / | Search |
| ? | This list, in the app |
| Esc | Close whatever is open |

## Offline and install

Add the site to the iPhone Home Screen (Share, then Add to Home Screen) to run it as an app with the glyph-dial icon. Offline, the app still opens, with the last NTS schedule and any LOCAL maps you've already opened; streams need a connection, and the page says so plainly.
