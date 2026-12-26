"""v1.K Wave 1 — source rows for the imagemill CSV (projects/lamill.pics/lamill-pics-wave1.csv).

Run: uv run scripts/specs/v1k-wave1.py   (writes the CSV; publish=yes only for approved rows)
One row per picture: its own scene AND its own wording. Then
`uv run scripts/specs/v1k-wave1-gallery.py` adds the publish=yes rows to gallery.json. imagemill makes the
textless background; compose_picture.py typesets `text` / `subtitle` later.
"""
import csv
import pathlib
import sys

SITE = "https://lamill.pics"
OUT = pathlib.Path.home() / "work/projects/droyfun/imagemill/projects/lamill.pics/lamill-pics-wave1.csv"

TAIL = (" The sky or background fills the whole upper part of the image right up to the top edge;"
        " keep the top third calm and plain, with no moon, lamps, window bars, branches or other detail in it."
        " One continuous photograph with no borders, frames, panels, color bands or split sections."
        " Square composition. No people's faces, no real people, no known characters."
        " Absolutely no text, letters, numbers, watermark, signature, brand or logo anywhere.")
DP_TAIL = (" Profile-picture composition: one clear subject in the centre, readable when cropped to a small circle;"
           " nothing important near the corners or edges. Soft, simple background.") + TAIL

# Publish gate: the operator approved all 85 pictures on 2026-12-26 (13 after one re-roll).
# A slug in HOLD stays publish=no and off the site.
APPROVED = "original wording, operator-approved 2026-12-26"
HOLD: set[str] = set()

# (hub, slug, lang, text, subtitle, tone, scene, alt, caption, meaning, keyword)
# text: "\n" splits title lines. meaning: English meaning (non-English rows).
R = []
def add(hub, slug, lang, text, sub, tone, scene, alt, caption, keyword, meaning=""):
    R.append(dict(hub=hub, slug=slug, lang=lang, text=text, sub=sub, tone=tone, scene=scene,
                  alt=alt, caption=caption, keyword=keyword, meaning=meaning))

GN = "good-night-images"
# A. Good night +30 — moon and stars 8
add(GN, "good-night-image-crescent-moon-over-hills", "en", "Good night", "Rest easy under the same moon.", "light",
    "Photograph: a thin crescent moon low over dark rolling hills at dusk, deep indigo sky fading to violet near the horizon, a few early stars.",
    "Crescent moon low over dark hills in an indigo night sky", "A crescent moon over the hills", "good night images")
add(GN, "good-night-image-milky-way-over-tea-hills", "en", "Good night", "The stars are out. Time to rest.", "light",
    "Photograph: the Milky Way rising over terraced tea hills in Munnar at night, a single small cottage light far below, clear dark sky.",
    "Milky Way over terraced tea hills with one cottage light", "Stars over the tea hills", "good night beautiful pic")
add(GN, "good-night-image-full-moon-over-sea", "en", "Good night", "Let the waves carry today away.", "light",
    "Photograph: a full moon low on the horizon over a calm sea, a long silver path of moonlight on the water, soft blue night sky above.",
    "Full moon rising over a calm sea with a silver path of light", "Moonlight on the sea", "good night images")
add(GN, "good-night-image-stars-over-desert-dunes", "en", "Good night", "Sleep under a sky full of stars.", "light",
    "Photograph: smooth sand dunes under a starry night sky, deep navy blue, the dunes softly lit by starlight in the lower part of the frame.",
    "Sand dunes under a deep blue starry night sky", "Stars over the dunes", "good night pictures")
add(GN, "good-night-image-moon-over-lighthouse", "en", "Good night", "Someone is keeping watch. Sleep well.", "light",
    "Photograph: a small white lighthouse on a rocky shore at night, its beam soft, a full moon low over the sea on the right, calm dark blue sky.",
    "Lighthouse on a rocky shore with the moon low over the sea", "A lighthouse at night", "good night images")
add(GN, "good-night-image-snowy-cabin-under-stars", "en", "Good night", "Warm blankets, quiet stars.", "light",
    "Photograph: a small wooden cabin with a glowing window in a snowy pine forest at night, stars in a clear dark sky.",
    "Snowy cabin with a glowing window under a starry sky", "A cabin in the snow at night", "good night pictures")
add(GN, "good-night-image-malayalam-moon-backwaters-chandran", "ml", "ശുഭരാത്രി", "നിലാവുപോലെ ശാന്തമായ ഉറക്കം", "light",
    "Photograph: a full moon reflected in still Kerala backwaters, silhouettes of coconut palms along the bank low in the frame, a small canoe tied at the edge.",
    "Full moon reflected in Kerala backwaters with palm silhouettes", "Moon over the backwaters", "malayalam good night images",
    "Good night | A sleep as calm as moonlight")
add(GN, "good-night-image-shooting-star-over-field", "en", "Good night", "Make a wish before you sleep.", "light",
    "Photograph: a shooting star crossing a clear night sky above a wide paddy field, faint stars, the field dark in the lower third.",
    "Shooting star over a dark paddy field at night", "A shooting star", "good night special images")
# sweet dreams 6
add(GN, "sweet-dreams-good-night-image-cloud-moon", "en", "Sweet dreams", "Good night, sleep tight.", "light",
    "Photograph: soft pastel clouds at twilight in lilac and pink, a pale crescent moon resting low among them, dreamy and gentle.",
    "Pastel lilac clouds with a pale crescent moon at twilight", "Sweet dreams among the clouds", "sweet dreams good night")
add(GN, "sweet-dreams-good-night-image-teddy-bear-blanket", "en", "Sweet dreams", "Snuggle in. Tomorrow can wait.", "light",
    "Photograph: a soft brown teddy bear tucked under a knitted blanket on a bed, warm bedside lamp glow, dark cosy room, the bear low in the frame.",
    "Teddy bear tucked under a knitted blanket by lamplight", "A teddy bear tucked in", "sweet dreams good night")
add(GN, "sweet-dreams-good-night-image-fireflies-forest", "en", "Sweet dreams", "May your night glow softly.", "light",
    "Photograph: hundreds of fireflies glowing among ferns in a dark forest clearing, deep green and black, soft bokeh.",
    "Fireflies glowing among ferns in a dark forest", "Fireflies in the forest", "sweet dreams good night")
add(GN, "sweet-dreams-good-night-image-hot-cocoa-window", "en", "Sweet dreams", "One last sip, then sleep.", "light",
    "Photograph: a mug of hot cocoa with steam on a wooden windowsill at night, dark blue sky outside, warm light on the mug, mug low in the frame.",
    "Steaming mug of cocoa on a windowsill at night", "Cocoa before bed", "sweet dreams good night")
add(GN, "sweet-dreams-good-night-image-lavender-field-dusk", "en", "Sweet dreams", "Close your eyes and drift away.", "light",
    "Photograph: rows of lavender in a field at late dusk, purple and deep blue tones, a faint first star, soft focus.",
    "Lavender field at late dusk in purple and blue", "Lavender at dusk", "sweet dreams good night")
add(GN, "sweet-dreams-good-night-image-malayalam-cradle-lamp", "ml", "നല്ല ഉറക്കം", "മധുരമുള്ള സ്വപ്നങ്ങൾ കാണൂ", "light",
    "Photograph: an empty wooden baby cradle with a soft white cloth, a small oil lamp glowing nearby on the floor, a dark Kerala home interior, warm and calm, the cradle low in the frame.",
    "Wooden cradle beside a small glowing oil lamp at night", "A cradle by lamplight", "sweet dreams good night",
    "A good sleep | Dream sweet dreams")
# love 6
add(GN, "good-night-love-pic-two-cups-candle", "en", "Good night, love", "Wish you were here.", "light",
    "Photograph: two cups of tea side by side on a small table with a lit candle, night city lights blurred in the background, the cups low in the frame.",
    "Two cups of tea beside a candle at night", "Two cups and a candle", "good night love pic")
add(GN, "good-night-love-pic-heart-lantern", "en", "Good night, my heart", "Dream of me.", "light",
    "Photograph: a small paper lantern with a heart-shaped cut-out glowing on a garden path at night, deep blue background.",
    "Paper lantern with a heart cut-out glowing at night", "A heart lantern", "good night love pic")
add(GN, "good-night-love-pic-red-rose-moonlight", "en", "Good night, sweetheart", "Thinking of you tonight.", "light",
    "Photograph: a single red rose lying on dark silk in a shaft of moonlight from a window, soft blue light, the rose low in the frame.",
    "Single red rose on dark silk in moonlight", "A rose in the moonlight", "good night love pic")
add(GN, "good-night-love-pic-couple-silhouette-beach", "en", "Good night, my love", "Every star is a thought of you.", "light",
    "Photograph: silhouettes of a couple sitting close on a beach at night seen from behind, a starry sky above the sea, faces not visible.",
    "Couple silhouette on a beach under the stars", "Together under the stars", "good night love pic")
add(GN, "good-night-love-pic-moon-two-swans", "en", "Good night, dear", "Close your eyes. I'm right here.", "light",
    "Photograph: two white swans on a dark lake at night, their necks forming a heart shape, moonlight on the water, swans low in the frame.",
    "Two swans forming a heart shape on a moonlit lake", "Two swans at night", "good night love pic")
add(GN, "good-night-love-pic-malayalam-jasmine-string", "ml", "ശുഭരാത്രി, പ്രിയേ", "നിന്നെ ഓർത്തുകൊണ്ട്", "light",
    "Photograph: a string of white jasmine flowers coiled on a dark wooden table beside a small brass lamp, night, warm glow, low in the frame.",
    "Jasmine string beside a small brass lamp at night", "Jasmine for someone dear", "good night love pic",
    "Good night, dear | Thinking of you")
# flowers and lamps 5
add(GN, "good-night-image-night-blooming-jasmine", "en", "Good night", "Let the night smell of jasmine.", "light",
    "Photograph: a branch of night-blooming jasmine with white flowers lit softly against a deep dark background, the flowers in the lower half.",
    "White night-blooming jasmine against a dark background", "Night jasmine", "good night beautiful pic")
add(GN, "good-night-image-diya-row-courtyard", "en", "Good night", "May your home stay warm and bright.", "light",
    "Photograph: a row of small clay oil lamps glowing along the edge of a courtyard at night, warm orange light, dark background, low in the frame.",
    "Row of clay oil lamps glowing along a courtyard at night", "Lamps in the courtyard", "good night special images")
add(GN, "good-night-image-lotus-candle-water", "en", "Good night", "Peace to you tonight.", "light",
    "Photograph: a floating candle inside a pink lotus flower on dark still water, its glow reflected, the lotus low in the frame.",
    "Floating candle in a pink lotus on dark water", "A lotus candle", "good night special images")
add(GN, "good-night-image-lantern-white-roses", "en", "Good night", "Soft light, softer dreams.", "light",
    "Photograph: an old brass lantern glowing beside a vase of white roses on a windowsill at night, deep blue sky outside.",
    "Brass lantern glowing beside white roses on a windowsill", "A lantern and white roses", "good night beautiful pic")
add(GN, "good-night-image-malayalam-nilavilakku-night", "ml", "ശുഭരാത്രി", "ശാന്തമായ ഒരു രാത്രി ആശംസിക്കുന്നു", "light",
    "Photograph: a lit brass nilavilakku oil lamp on a polished red-oxide floor of a dark Kerala home, its flames glowing, low in the frame.",
    "Lit brass nilavilakku lamp on a red-oxide floor at night", "A nilavilakku at night", "malayalam good night images",
    "Good night | Wishing you a peaceful night")
# family and friends 5
add(GN, "good-night-image-family-home-lights", "en", "Good night, family", "Safe, together, at home.", "light",
    "Photograph: a cosy two-storey house at night with warm lights in every window, a garden with a swing in front, a clear dark blue sky.",
    "House with warm lights in every window at night", "Home at night", "good night images")
add(GN, "good-night-image-friends-bonfire-stars", "en", "Good night, friends", "Same stars, different rooftops.", "light",
    "Photograph: a small campfire with four empty camping chairs around it under a starry sky, embers glowing, the fire low in the frame.",
    "Campfire with four empty chairs under a starry sky", "Campfire with friends", "good night images")
add(GN, "good-night-image-parents-porch-swing", "en", "Good night, Appa and Amma", "Sleep well. Love you both.", "light",
    "Photograph: a wooden porch swing with two cushions on a veranda at night, a small table lamp glowing on the floor beside it, plants in pots, no hanging lamps, the swing low in the frame, dark plain night sky above.",
    "Porch swing with two cushions beside a glowing lamp", "The porch swing", "good night images")
add(GN, "good-night-image-little-one-fairy-lights", "en", "Good night, little one", "Sweet dreams from your big sister.", "light",
    "Photograph: a child's bedroom with fairy lights along the headboard, a plush rabbit on the pillow, dim and cosy, no people.",
    "Child's bed with fairy lights and a plush rabbit", "Fairy lights in a child's room", "good night images")
add(GN, "good-night-image-group-chat-tea-glasses", "en", "Good night, gang", "Same time tomorrow?", "light",
    "Photograph: five small glasses of chai on a roadside tea stall counter at night, a warm bulb light, dark street behind, the glasses low in the frame.",
    "Five glasses of chai on a tea stall counter at night", "Chai with the gang", "good night pictures")

SAD = "dp/sad"
# B. Sad DP 15 — 0–5 words, one subject
add(SAD, "sad-dp-rain-on-window", "en", "Mood off.", "", "light",
    "Photograph: raindrops streaming down a window pane at night, blurred city lights behind in blue and grey.",
    "Raindrops on a window pane with blurred lights behind", "Rain on the window", "mood off dp")
add(SAD, "sad-dp-empty-bench-rain", "en", "Some days are heavy.", "", "light",
    "Photograph: an empty wooden park bench in the rain on a wet path, a short street lamp to one side whose top stays below the middle of the frame, misty grey-blue tones, the bench in the centre.",
    "Empty park bench in the rain under a street lamp", "An empty bench in the rain", "sad dp")
add(SAD, "sad-dp-wilted-rose", "en", "Still hurts.", "", "light",
    "Photograph: a single wilted red rose with drooping petals lying on a dark grey table, a few fallen petals beside it, soft side light.",
    "Wilted red rose with fallen petals on a dark table", "A wilted rose", "broken heart dp")
add(SAD, "sad-dp-cracked-heart-stone", "en", "Broken, not finished.", "", "dark",
    "Photograph: a heart-shaped grey stone with a crack running through it, resting on wet sand at the shoreline, overcast light.",
    "Cracked heart-shaped stone on wet sand", "A cracked heart stone", "broken heart dp")
add(SAD, "sad-dp-heart-on-fogged-glass", "en", "Missing you.", "", "light",
    "Photograph: a small heart shape drawn with a finger on a fogged window, rain beyond it, cool blue light, the heart in the centre.",
    "Heart drawn on a fogged rainy window", "A heart on the fogged glass", "broken heart dp")
add(SAD, "sad-dp-cold-tea-cup", "en", "Tea's gone cold.", "", "dark",
    "Photograph: a forgotten cup of tea on a windowsill on a grey rainy afternoon, no steam, rain outside, muted colours.",
    "Forgotten cup of tea on a rainy windowsill", "Cold tea by the window", "sad whatsapp dp")
add(SAD, "sad-dp-umbrella-alone-street", "en", "Walking it off.", "", "light",
    "Photograph: a person seen from behind holding a black umbrella on a dim wet street at night, reflections of street lamps, small figure in the centre, face not visible.",
    "Person with an umbrella from behind on a wet night street", "An umbrella on a wet street", "alone sad dp")
add(SAD, "sad-dp-paper-boat-puddle", "en", "Drifting.", "", "light",
    "Photograph: a small white paper boat in a rain puddle on a dark road, raindrops making rings around it, grey tones.",
    "Paper boat in a rain puddle with raindrop rings", "A paper boat in the rain", "sad whatsapp dp")
add(SAD, "sad-dp-dim-street-lamp", "en", "Quiet tonight.", "", "light",
    "Photograph: a single old street lamp glowing in thick fog on an empty road at night, soft halo, dark blue-grey surroundings.",
    "Single street lamp glowing in fog on an empty road", "A lamp in the fog", "alone sad dp")
add(SAD, "sad-dp-phone-face-down", "en", "Left on read.", "", "light",
    "Photograph: a smartphone lying face down on a dark wooden bedside table beside an unlit lamp, dim blue night light, no screen visible, no brand.",
    "Phone lying face down on a dark bedside table", "A phone face down", "mood off dp")
add(SAD, "sad-dp-single-leaf-falling", "en", "Letting go.", "", "dark",
    "Photograph: one orange autumn leaf falling against a soft grey sky, a bare branch low in the frame, shallow depth of field.",
    "Single autumn leaf falling against a grey sky", "A falling leaf", "sad dp")
add(SAD, "sad-dp-boy-silhouette-window-rain", "en", "Lost in thoughts.", "", "light",
    "Photograph: silhouette of a young man sitting on the floor by a large rainy window, seen from behind, knees up, blue-grey light, face not visible.",
    "Silhouette of a young man by a rainy window, seen from behind", "Sitting by the rainy window", "alone sad dp")
add(SAD, "sad-dp-girl-silhouette-hoodie-rain", "en", "Not okay today.", "", "light",
    "Photograph: a young woman in a grey hoodie seen from behind, standing under a bus shelter in the rain at dusk, wet street, face not visible.",
    "Young woman in a hoodie under a bus shelter in the rain, from behind", "Waiting in the rain", "sad whatsapp dp")
add(SAD, "sad-dp-torn-paper-heart", "en", "Heart on mute.", "", "light",
    "Photograph: a red paper heart torn into two pieces on a plain grey background, the pieces slightly apart, soft shadow.",
    "Red paper heart torn in two on a grey background", "A torn paper heart", "broken heart dp")
add(SAD, "sad-dp-smiley-balloon-rain", "en", "Smiling outside.", "", "dark",
    "Photograph: a small yellow smiley-face balloon tied low to a wet railing in the rain, slightly deflated, its top below the middle of the image, grey street behind, the balloon in the centre.",
    "Half-deflated smiley balloon tied to a wet railing in the rain", "A smiley balloon in the rain", "mood off dp")

ALONE = "dp/alone"
# C. Alone DP 8
add(ALONE, "alone-dp-lone-tree-field", "en", "Alone, not lonely.", "", "light",
    "Photograph: a single tree standing in the middle of a wide green field under a soft blue sky, the tree small and in the centre-lower part of the frame.",
    "Single tree in the middle of a wide green field", "A lone tree", "alone dp")
add(ALONE, "alone-dp-boat-on-misty-lake", "en", "My own pace.", "", "dark",
    "Photograph: one small wooden rowing boat on a still misty lake at dawn, soft grey-blue light, the boat in the centre.",
    "Single rowing boat on a misty lake at dawn", "A boat on the misty lake", "alone dp")
add(ALONE, "alone-dp-chair-by-window", "en", "Just me.", "", "dark",
    "Photograph: one armchair facing a large window with soft afternoon light and plants, a quiet empty room, the chair in the centre.",
    "Single armchair facing a sunlit window", "A chair by the window", "alone dp")
add(ALONE, "alone-dp-boy-walking-beach", "en", "Walking my own way.", "", "light",
    "Photograph: a young man seen from far behind walking alone along a flat sandy beach at sunset, footprints behind him, small figure in the centre, face not visible.",
    "Young man walking alone on a beach at sunset, seen from behind", "A walk on the beach", "alone dp")
add(ALONE, "alone-dp-girl-reading-under-tree", "en", "Quiet is my place.", "", "dark",
    "Photograph: a young woman seen from behind sitting under a big shady tree on grass, reading a book, warm afternoon light, face not visible.",
    "Young woman reading under a tree, seen from behind", "Reading under a tree", "alone dp")
add(ALONE, "alone-dp-bicycle-street-lamp", "en", "On my own time.", "", "light",
    "Photograph: an old bicycle leaning against a low stone wall on a quiet cobbled lane at blue hour, warm light from a window, no lamp posts, the bicycle in the centre of the lower half.",
    "Bicycle leaning on a stone wall in a quiet lane at dusk", "A bicycle on a quiet lane", "alone dp")
add(ALONE, "alone-dp-deer-in-mist", "en", "Peace in silence.", "", "light",
    "Photograph: a single deer standing in a misty meadow at sunrise, soft golden light, the deer small in the centre.",
    "Single deer standing in a misty meadow at sunrise", "A deer in the mist", "alone dp")
add(ALONE, "alone-dp-coffee-and-rain-cafe", "en", "One cup, one view.", "", "light",
    "Photograph: a single cup of coffee on a small round café table by a rain-streaked window, warm interior light, the cup in the centre.",
    "Single coffee cup on a café table by a rainy window", "Coffee for one", "alone dp")

ATT = "dp/attitude"
# D. Attitude +7
add(ATT, "attitude-dp-chess-king", "en", "Kings move quietly.", "", "light",
    "Photograph: a black chess king piece standing alone on a chessboard with fallen pieces blurred behind it, dramatic side light, dark background.",
    "Black chess king standing on a board with fallen pieces behind", "The chess king", "attitude dp")
add(ATT, "attitude-dp-wolf-in-snow", "en", "Own lane. Own pace.", "", "dark",
    "Photograph: a grey wolf standing alone in falling snow some distance away, looking straight ahead, small in the lower half of the image, soft grey snowy sky above, the wolf in the centre.",
    "Grey wolf standing in falling snow", "A wolf in the snow", "attitude dp")
add(ATT, "attitude-dp-sunglasses-reflection", "en", "Not for everyone.", "", "light",
    "Photograph: a pair of black sunglasses on a dark marble table reflecting a sunset sky in the lenses, no brand, the sunglasses in the centre.",
    "Black sunglasses on marble reflecting a sunset", "Sunglasses at sunset", "attitude dp")
add(ATT, "attitude-dp-motorbike-road", "en", "Proof over promises.", "", "light",
    "Photograph: a black motorcycle with no badges or logos parked on an empty mountain road at golden hour, side view, the bike in the centre.",
    "Unbranded black motorcycle on an empty mountain road", "A motorcycle on the open road", "attitude dp")
add(ATT, "attitude-dp-tiger-eyes", "en", "Calm. Focused. Ready.", "", "light",
    "Photograph: a tiger lying in long grass looking straight ahead in soft jungle light, its head in the lower half of the image, dark green blurred background above it, the tiger in the centre.",
    "Tiger in long grass looking straight ahead", "A tiger's stare", "attitude dp")
add(ATT, "attitude-dp-crown-on-books", "en", "Rare, not rude.", "", "light",
    "Photograph: a small golden crown resting on a stack of books on a dark velvet cloth, dramatic warm light, the crown in the centre.",
    "Golden crown on a stack of books with dramatic light", "A crown on the books", "attitude dp")
add(ATT, "attitude-dp-boy-hoodie-city-lights", "en", "Built for this.", "", "light",
    "Photograph: a young man in a black hoodie seen from behind standing on a pavement facing blurred city lights at night, face not visible, small in the centre.",
    "Young man in a hoodie facing blurred city lights at night, from behind", "Facing the city lights", "attitude dp")

SK = "sankranti-images"
KITE_RULE = " Kites are plain colours with no letters, symbols or faces."
# E. Sankranti 15 — Marathi 6, Telugu 3, Hindi 3, English 3 (2027 on ≤ 3: mr, te, hi one each)
add(SK, "makar-sankranti-wishes-marathi-tilgul-ghya-god-god-bola", "mr", "तिळगूळ घ्या,\nगोड गोड बोला", "मकर संक्रांतीच्या हार्दिक शुभेच्छा", "light",
    "Photograph: a brass plate of tilgul ladoos and sesame sweets on a festive cloth, a few marigold flowers and a small kite beside it, warm daylight, low in the frame." + KITE_RULE,
    "Plate of tilgul ladoos with marigolds and a small kite", "Tilgul on a festive plate", "makar sankranti wishes in marathi",
    "Take til-gul, speak sweetly | Heartfelt Makar Sankranti wishes")
add(SK, "makar-sankranti-wishes-marathi-kites-blue-sky", "mr", "आकाशात पतंग,\nमनात आनंद", "संक्रांतीच्या गोड शुभेच्छा", "dark",
    "Photograph: a few colourful kites flying just above old rooftops in a bright clear blue sky; every kite stays in the lower half of the image, the upper half is empty blue sky." + KITE_RULE,
    "Colourful kites flying over rooftops in a blue sky", "Kites over the rooftops", "makar sankranti wishes in marathi",
    "Kites in the sky, joy in the heart | Sweet Sankranti wishes")
add(SK, "makar-sankranti-wishes-marathi-2027-sugarcane-sunrise", "mr", "मकर संक्रांती 2027", "नव्या वर्षातला पहिला गोड सण", "dark",
    "Photograph: a sugarcane field at sunrise in Maharashtra, golden light through the tall canes, a soft clear sky.",
    "Sugarcane field at golden sunrise", "Sugarcane at sunrise", "makar sankranti wishes in marathi",
    "Makar Sankranti 2027 | The first sweet festival of the new year")
add(SK, "makar-sankranti-wishes-marathi-til-gul-sweetness", "mr", "तिळाची स्निग्धता,\nगुळाची गोडी", "आयुष्यभर तुमच्या सोबत राहो", "light",
    "Photograph: a close-up of white sesame seeds and a block of golden jaggery on a dark wooden board, warm side light, low in the frame.",
    "White sesame seeds and golden jaggery on a dark board", "Sesame and jaggery", "makar sankranti wishes in marathi",
    "The warmth of sesame, the sweetness of jaggery | May they stay with you all your life")
add(SK, "makar-sankranti-wishes-marathi-rangoli-haldi-kunku", "mr", "मकर संक्रांतीच्या\nहार्दिक शुभेच्छा", "घरात सुख, शांती आणि समृद्धी नांदो", "light",
    "Photograph: a colourful geometric rangoli of flowers and dots at a house doorstep, a pair of small clay pots and sugarcane pieces beside it, morning light. The rangoli has only geometric and floral patterns.",
    "Geometric rangoli at a doorstep with clay pots and sugarcane", "Rangoli at the door", "makar sankranti wishes in marathi",
    "Heartfelt Makar Sankranti wishes | May happiness, peace and prosperity live in your home")
add(SK, "makar-sankranti-wishes-marathi-family-kite-terrace", "mr", "गोड बोला,\nगोड रहा", "संक्रांतीच्या शुभेच्छा, सर्व कुटुंबाला", "dark",
    "Photograph: a spool of kite string and two colourful kites resting on a sunny terrace wall, a blue sky above, the terrace low in the frame." + KITE_RULE,
    "Kite spool and two kites on a sunny terrace wall", "Kites on the terrace", "makar sankranti wishes in marathi",
    "Speak sweetly, stay sweet | Sankranti wishes to the whole family")
add(SK, "sankranti-wishes-telugu-muggulu-sankranthi-subhakankshalu", "te", "సంక్రాంతి శుభాకాంక్షలు", "మీ ఇంట సిరిసంపదలు నిండాలి", "light",
    "Photograph: a large colourful muggu (rangoli) of dots and flowers in a village courtyard at morning, sugarcane stalks and clay pots at the side. Only geometric and floral patterns.",
    "Large colourful rangoli in a village courtyard with sugarcane", "Muggulu in the courtyard", "sankranti wishes telugu",
    "Sankranti wishes | May your home fill with wealth and prosperity")
add(SK, "sankranti-wishes-telugu-2027-harvest-paddy", "te", "మకర సంక్రాంతి\nశుభాకాంక్షలు 2027", "", "dark",
    "Photograph: golden paddy sheaves stacked in a harvested field at sunrise in Andhra Pradesh, a bullock cart far away, soft clear sky.",
    "Golden paddy sheaves in a harvested field at sunrise", "The paddy harvest", "sankranti wishes telugu",
    "Makar Sankranti wishes 2027")
add(SK, "sankranti-wishes-telugu-bhogi-sankranti-kanuma", "te", "భోగి, సంక్రాంతి, కనుమ", "పండుగ శుభాకాంక్షలు", "dark",
    "Photograph: a colourful rangoli in front of a low village house doorway with mango-leaf garlands, sugarcane and bananas, morning light, the house small and in the lower half with plain clear sky filling the upper half. Only geometric and floral patterns.",
    "Village doorway with mango-leaf garland, rangoli and sugarcane", "A festive doorway", "sankranti wishes telugu",
    "Bhogi, Sankranti, Kanuma | Festival wishes")
add(SK, "makar-sankranti-wishes-hindi-hardik-shubhkamnaye", "hi", "मकर संक्रांति की\nहार्दिक शुभकामनाएं", "", "dark",
    "Photograph: bright kites and spools of string resting on a rooftop in Gujarat, everything in the lower half of the image; the upper half is plain clear morning sky with no kites in it." + KITE_RULE,
    "Bright kites and spools of string on a rooftop", "Kites on the rooftop", "sankranti wishes in hindi",
    "Heartfelt wishes for Makar Sankranti")
add(SK, "makar-sankranti-wishes-hindi-khushiyon-ki-patang", "hi", "खुशियों की पतंग\nऊँची उड़े", "मकर संक्रांति मुबारक हो", "dark",
    "Photograph: one big orange kite flying high in a soft blue sky, its long tail curving, a few small clouds, the kite in the lower half." + KITE_RULE,
    "Single orange kite flying high in a blue sky", "A kite flying high", "sankranti wishes in hindi",
    "May the kite of happiness fly high | Happy Makar Sankranti")
add(SK, "makar-sankranti-wishes-hindi-2027-nayi-fasal", "hi", "नई फसल, नई उम्मीदें", "शुभ मकर संक्रांति 2027", "dark",
    "Photograph: a wheat and mustard field at sunrise in north India, yellow mustard flowers in front, soft golden sky.",
    "Mustard and wheat field at sunrise", "A field at sunrise", "sankranti wishes in hindi",
    "New harvest, new hopes | Happy Makar Sankranti 2027")
add(SK, "happy-makar-sankranti-wishes-tilgul-kite-plate", "en", "Happy Makar Sankranti", "Sweet words, high kites, a full harvest.", "light",
    "Photograph: a wooden tray with sesame ladoos, chikki pieces, a small red kite and sugarcane pieces, top-down, warm light, the tray in the lower half." + KITE_RULE,
    "Tray of sesame ladoos, chikki, sugarcane and a small red kite", "Sankranti treats", "makar sankranti wishes")
add(SK, "happy-makar-sankranti-images-kite-sunset", "en", "Happy Sankranti", "May your year fly as high as your kite.", "light",
    "Photograph: silhouettes of three kites low over a town skyline at sunset, all kites in the lower half of the image; the upper half is plain warm orange sky with nothing in it." + KITE_RULE,
    "Kite silhouettes against an orange sunset sky", "Kites at sunset", "makar sankranti images")
add(SK, "happy-makar-sankranti-wishes-harvest-sugarcane-bundle", "en", "Happy Makar Sankranti", "Warm wishes to you and your family.", "dark",
    "Photograph: short bundles of fresh sugarcane lying on the ground against a low mud wall, marigold garlands, a basket of harvest grain, morning light; the sugarcane and wall stay in the lower half, plain pale sky above.",
    "Sugarcane bundles with marigold garlands against a mud wall", "Sugarcane and marigolds", "happy makar sankranti")

PG = "pongal-images"
# F. Pongal 10 — Tamil 8, English 2 (2027 on 2)
add(PG, "pongal-wishes-in-tamil-iniya-pongal-nalvazhthukkal-pot", "ta", "இனிய பொங்கல்\nநல்வாழ்த்துக்கள்", "", "light",
    "Photograph: a decorated clay pot with sweet pongal boiling over, tied with turmeric leaves, on a wood fire outdoors, sugarcane stalks beside it, morning light, low in the frame.",
    "Clay pot of pongal boiling over on a wood fire with sugarcane", "Pongal boiling over", "pongal wishes in tamil",
    "Happy Pongal wishes")
add(PG, "pongal-wishes-in-tamil-pongalo-pongal-kolam", "ta", "பொங்கலோ பொங்கல்!", "இனிய பொங்கல் வாழ்த்துக்கள்", "light",
    "Photograph: a large white and colourful kolam of dots and loops in front of a village house at dawn, a brass pot and sugarcane at the side. Only geometric and floral patterns.",
    "Large colourful kolam at a village doorstep with sugarcane", "Kolam at dawn", "pongal wishes in tamil",
    "Pongalo Pongal! (the festival cheer) | Happy Pongal wishes")
add(PG, "pongal-wishes-in-tamil-thai-piranthal-vazhi-pirakkum", "ta", "தை பிறந்தால்\nவழி பிறக்கும்", "இனிய பொங்கல் நல்வாழ்த்துக்கள்", "dark",
    "Photograph: a village road between green paddy fields at sunrise in Tamil Nadu, palm trees far away, soft clear sky.",
    "Village road between paddy fields at sunrise", "A road through the fields", "pongal wishes in tamil",
    "When Thai (the month) is born, a way will open — a traditional saying | Happy Pongal wishes")
add(PG, "pongal-wishes-in-tamil-uzhavar-thirunal-harvest", "ta", "உழவர் திருநாள்\nவாழ்த்துக்கள்", "உழைப்புக்கு நன்றி", "dark",
    "Photograph: freshly harvested paddy sheaves and a sickle resting on a bund in a golden field at sunrise, no people.",
    "Harvested paddy sheaves on a field bund at sunrise", "The harvest", "pongal wishes in tamil",
    "Farmers' festival wishes | Thanks for the hard work")
add(PG, "pongal-wishes-in-tamil-thai-thirunal-sugarcane", "ta", "இனிய தைத்திருநாள்\nநல்வாழ்த்துக்கள்", "", "dark",
    "Photograph: a brass pongal pot with short sugarcane pieces, turmeric plants and bananas on a banana leaf, everything low in the lower half of the image and nothing taller than the middle, warm light, plain soft sky above.",
    "Brass pongal pot with sugarcane, turmeric and bananas", "Sugarcane and the pongal pot", "pongal wishes in tamil",
    "Happy Thai Thirunal wishes")
add(PG, "pongal-wishes-in-tamil-mattu-pongal-cows", "ta", "மாட்டுப் பொங்கல்\nநல்வாழ்த்துக்கள்", "", "light",
    "Photograph: two cows with brightly painted horns and flower garlands standing a little way off in a village yard at morning, the cows small and entirely in the lower half of the image, a kolam on the ground, plain clear sky above. Only geometric and floral patterns.",
    "Two cows with painted horns and garlands in a village yard", "Cows dressed for Mattu Pongal", "pongal wishes in tamil",
    "Mattu Pongal wishes")
add(PG, "pongal-wishes-in-tamil-2027-inimai-pongattum", "ta", "இனிய பொங்கல் 2027", "இனிமை பொங்கட்டும்", "light",
    "Photograph: a bowl of sweet sakkarai pongal topped with cashews, raisins and ghee on a banana leaf, a few sugarcane pieces, warm light, low in the frame.",
    "Bowl of sweet pongal with cashews on a banana leaf", "Sweet pongal", "pongal wishes in tamil",
    "Happy Pongal 2027 | May sweetness overflow")
add(PG, "pongal-wishes-in-tamil-family-kudumbathudan", "ta", "குடும்பத்துடன்\nஇனிய பொங்கல்", "அன்பும் மகிழ்ச்சியும் நிறையட்டும்", "light",
    "Photograph: a low village house veranda seen from a distance at morning with mango-leaf thoranam over the door, a kolam, clay pots and sugarcane, the house entirely in the lower half with plain clear sky filling the upper half, no people. Only geometric and floral patterns.",
    "Village veranda with mango-leaf garland, kolam and clay pots", "A festive veranda", "pongal wishes in tamil",
    "A sweet Pongal with family | May love and happiness fill your home")
add(PG, "happy-pongal-images-pot-sunrise", "en", "Happy Pongal", "May your home overflow with joy.", "light",
    "Photograph: a clay pongal pot boiling over on an open hearth in a courtyard at sunrise, smoke curling, sugarcane leaning nearby, low in the frame.",
    "Clay pongal pot boiling over at sunrise", "Pongal at sunrise", "happy pongal images")
add(PG, "happy-pongal-wishes-2027-harvest-basket", "en", "Happy Pongal 2027", "A sweet harvest to you and your family.", "dark",
    "Photograph: a woven basket of fresh turmeric, sugarcane pieces, bananas and rice on a sunlit mud floor, a pale clear sky through a doorway.",
    "Basket of turmeric, sugarcane, bananas and rice", "A harvest basket", "happy pongal")


def main() -> None:
    by_hub: dict[str, int] = {}
    seen_slug, seen_text = set(), set()
    for r in R:
        by_hub[r["hub"]] = by_hub.get(r["hub"], 0) + 1
        assert r["slug"] not in seen_slug, r["slug"]; seen_slug.add(r["slug"])
        key = (r["text"] + "|" + r["sub"]).lower()
        assert key not in seen_text, key; seen_text.add(key)
        assert r["lang"] == "en" or r["meaning"], r["slug"]
    want = {GN: 30, SAD: 15, ALONE: 8, ATT: 7, SK: 15, PG: 10}
    assert by_hub == want, by_hub
    for hub in (SK, PG):
        assert sum("2027" in r["text"] + r["sub"] for r in R if r["hub"] == hub) <= 3, hub
    OUT.parent.mkdir(parents=True, exist_ok=True)
    cols = ["filename", "page_url", "prompt", "alt_text", "caption", "source_ref", "publish",
            "overlay_text", "subtitle", "tone", "placement", "language", "english_meaning", "primary_keyword"]
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        # Test rows first so `imagemill run --limit 3` covers a DP circle, Tamil and Telugu.
        test = ["sad-dp-empty-bench-rain", "pongal-wishes-in-tamil-pongalo-pongal-kolam",
                "sankranti-wishes-telugu-muggulu-sankranthi-subhakankshalu"]
        for r in sorted(R, key=lambda r: test.index(r["slug"]) if r["slug"] in test else len(test)):
            dp = r["hub"].startswith("dp/")
            w.writerow({"filename": f"{r['slug']}.webp", "page_url": f"{SITE}/{r['hub']}/{r['slug']}/",
                        "prompt": r["scene"] + (DP_TAIL if dp else TAIL), "alt_text": r["alt"], "caption": r["caption"],
                        "source_ref": APPROVED if r["slug"] not in HOLD else "", "publish": "no" if r["slug"] in HOLD else "yes", "overlay_text": r["text"].replace("\n", " / "),
                        "subtitle": r["sub"], "tone": r["tone"], "placement": "circle" if dp else "", "language": r["lang"],
                        "english_meaning": r["meaning"], "primary_keyword": r["keyword"]})
    print(f"✓ {len(R)} rows → {OUT}", file=sys.stderr)


if __name__ == "__main__":
    main()
