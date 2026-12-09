# Addis Diaries — daily travel series (Safwan approved the idea 6 Dec 2026)

One travel carousel per day at 19:26 Dubai time, separate from the 3 trending posts and the Marketing Class.
Each post covers ONE day of Safwan's Addis Ababa trip, in order (Day 01 = 30 Nov 2026), even if that
leaves the series a week or more behind. Safwan said not to catch up: 1 post a day, always.

## Fixed series look (so the grid shows 3 clear lanes: maroon = Marketing Class, varied = daily posts, cream photo frames = travel)
- Cover: Safwan's REAL trip photo (a selfie when the day has one) inside a cream #EFE6D4 border, thin green/gold/coffee
  stripe on top, green passport stamp "ADDIS · DAY NN · dd·mm·yy" bottom-right of the photo,
  "ADDIS DIARIES" + "@safwanistaa · 1/N · swipe" + italic Fraunces title + one Sudanese Arabic line.
- Inner slides: cream journal pages, same stripe, header "ADDIS DIARIES · DAY NN" + counter, green kicker label,
  taped photo prints with mono captions, his own words as quotes (Arabic + English gist), footer "@safwanistaa · next stop →".
- Second-to-last slide (when the day has a new word): AMHARIC WORD OF THE DAY in Noto Sans Ethiopic + transliteration + meaning EN/AR.
- Last slide: day stamp + "SMOKE-FREE · DAY X" (X = days since 12 Aug 2026; 30 Nov = 110) + one line on the night + "YOUR TURN" question EN/AR. No swipe cue ("see you tomorrow").
- Fonts: Fraunces, Spline Sans Mono, IBM Plex Sans Arabic, Noto Sans Ethiopic (from google/fonts ofl/…). Never a fallback font.
- `build_day01.py` is the reference: copy it, keep CSS/cover()/frame()/stamp()/print_photo()/quote()/word_card()/last_slide() unchanged, change DAY and the slide bodies.

## Content rules (Safwan, 6 Dec 2026)
- NEVER mention or show beer/alcohol, drinking, or bottles on a table/shelf. Nightlife itself is fine (the 10-minute
  "school disco" nightclub story, the lively bar street like Bangla Road) as long as no drinking is mentioned or shown.
- Humour is self-roast about Safwan only. Ethiopia, Addis and its people are always shown warmly and respectfully.
- Friends stay unnamed ("a friend", "the crew") unless Safwan says they agreed. No hotel name, no live location.
- Photos of strangers: only if their face is not recognisable; crop (e.g. the coffee-pour photo → jebena + cup only).
- Only use files listed for that day in posts/addis/BRIEFS.md; skip anything marked x- / DO NOT USE.
- English Gen Z-light; Arabic in Sudanese dialect; use his real quotes from the brief where possible. No medical claims.
- ETHIOPIA FUN FACT (Safwan, 9 Dec 2026): every post carries one verified fun or unusual fact about Ethiopia, on its own slide
  (fact_card() in posts/addis/ready/day06/src/build_days06-10.py) placed before the word/last slide, and one line in the caption.
  Used so far: D06 calendar is 2019, D07 13 months, D08 Ethiopian clock, D09 Addis altitude/'new flower', D10 Genna on 7 Jan. Don't repeat one.
- 7–9 slides. Every JPEG checked visually before publishing (no clipped text, Arabic in IBM Plex Sans Arabic RTL, Ethiopic renders, faces visible).
