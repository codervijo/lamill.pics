"""v1.K Wave 1 — write approved pictures + hub copy into src/data/gallery.json.

Run: uv run scripts/specs/v1k-wave1-gallery.py
Publish gate: only CSV rows with publish=yes (and a source_ref) are added. Rows
still at publish=no are removed if present. Re-runnable: pictures are keyed by slug.
Hub copy for the new categories lives here; counts come from {count} tokens.
"""
import csv
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
GALLERY = ROOT / "src/data/gallery.json"
PLACEHOLDERS = ROOT / "src/data/gallery-placeholders.json"
CSV = pathlib.Path.home() / "work/projects/droyfun/imagemill/projects/lamill.pics/lamill-pics-wave1.csv"

LANG_NAME = {"ml": "Malayalam", "hi": "Hindi", "mr": "Marathi", "ta": "Tamil", "te": "Telugu"}

# Picture-page wording per hub: h1 prefix, and the phrase used in the meta description.
HUB = {
    "good-night-images": ("Good Night Image", "good night image"),
    "dp/sad": ("Sad DP", "sad DP for WhatsApp"),
    "dp/alone": ("Alone DP", "alone DP for WhatsApp"),
    "dp/attitude": ("Attitude DP", "attitude DP for WhatsApp"),
    "sankranti-images": ("Makar Sankranti Wishes", "Makar Sankranti wishes image"),
    "pongal-images": ("Pongal Wishes", "Pongal wishes image"),
}
# Third sentence of each picture's `about`, per hub (the first two are the picture's own).
USE = {
    "good-night-images": "Type your own good night line and it replaces the words on the picture.",
    "dp/sad": "The words sit in the middle so they stay inside the round DP crop; type your own and they replace these.",
    "dp/alone": "The subject sits in the centre, so it still reads as a tiny round DP; your own words replace the line.",
    "dp/attitude": "One subject and a few words keep it sharp in the DP circle; type your own line to replace it.",
    "sankranti-images": "Send it as it is, or type your own Sankranti wish and it replaces the wording.",
    "pongal-images": "Send it as it is, or type your own Pongal wish and it replaces the wording.",
}

NEW_CATEGORIES = [
    {
        "slug": "dp/sad", "name": "Sad DP", "short": "Sad",
        "intro": "For the days that feel heavy. A few words, said quietly.",
        "card": "Rainy, quiet DPs for a heavy day", "art": "sad-dp-empty-bench-rain",
        "query": "sad dp", "h1": "Sad DP for WhatsApp",
        "title": "Sad DP for WhatsApp: Rainy, Quiet Pictures",
        "description": "Sad DPs for WhatsApp: rain on a window, an empty bench, a wilted rose, each with two or three words. Free, or write your own line.",
        "answer": "A sad DP lets people know you are having a hard time without writing a long status. There are {count} sad DPs here, all free square pictures made to read in the small WhatsApp circle: rain on a window, an empty bench, a wilted rose, a cup of tea gone cold, each with a short line such as “Mood off.” or “Still hurts.” You can replace the words with your own.",
        "sections": [
            {"heading": "Why sad DPs use rain and empty places", "body": [
                "Nothing in these pictures shows a face. Rain on glass, a bench nobody is sitting on, a paper boat in a puddle and a single falling leaf carry the feeling instead, and they still read when WhatsApp shrinks the picture to a circle the size of a fingertip. The words sit in the middle, away from the edges the circle cuts off."]},
            {"heading": "Keep your sad line short", "body": [
                "Two or three words survive at DP size: “Left on read.”, “Heart on mute.”, “Not okay today.” If you type your own, keep it that short. Your line replaces the one on the picture and is set as real text, so Malayalam, Hindi or Tamil letters come out correctly."]},
            {"heading": "When it is more than a bad day", "body": [
                "A DP can say what is hard to say out loud, and the people who see it may ask how you are. If the low feeling stays for weeks, talking to someone you trust helps far more than any picture."]},
        ],
        "faq": [
            {"q": "Can I download a sad DP without signing up?", "a": "Yes. Open a picture and download it as a 1080 × 1080 PNG. There is no account and no sign-up."},
            {"q": "Can I write my own line on a sad DP?", "a": "Yes. Type it under “Add a name or message” and it replaces the words on the picture. Keep it to a few words so it fits inside the DP circle."},
            {"q": "Why do the sad DPs not show faces?", "a": "An empty scene reads at tiny sizes and does not put anyone’s face on your profile. Two show a figure from behind, at a rainy window and in a hoodie in the rain, with no face visible."},
            {"q": "What is the difference between a sad DP and an alone DP?", "a": "A sad DP is about hurt: heartbreak, missing someone, a bad day. An alone DP is calmer, about choosing your own company. The alone DPs have their own page."},
        ],
        "generator": {"heading": "Say how you feel, in a few words.", "example": "Not today."},
        "related": ["dp/alone", "dp/attitude", "good-night-images"],
    },
    {
        "slug": "dp/alone", "name": "Alone DP", "short": "Alone",
        "intro": "Happy in your own company. Pictures that say so.",
        "card": "Calm DPs for your own company", "art": "alone-dp-lone-tree-field",
        "query": "alone dp", "h1": "Alone DP for WhatsApp",
        "title": "Alone DP for WhatsApp: Calm, Solo Pictures",
        "description": "Alone DPs for WhatsApp: a lone tree, a boat on a misty lake, coffee for one, with a short line like “Alone, not lonely.” Free, no sign-up.",
        "answer": "An alone DP is a profile picture for when you are happy in your own company, or want people to know you need some space. There are {count} here, free square pictures with one subject in the middle: a lone tree in a field, a rowing boat on a misty lake, a deer in the fog, one cup of coffee in a rainy café, with lines like “Alone, not lonely.” and “My own pace.”",
        "sections": [
            {"heading": "Alone is not the same as sad", "body": [
                "These pictures are calm rather than heartbroken. The light is soft, the scenes are open, and the lines are about choosing quiet: “Just me.”, “Peace in silence.”, “On my own time.” If you want something heavier, about hurt or missing someone, a sad DP is the better fit."]},
            {"heading": "Picking an alone DP that works in the circle", "body": [
                "Each picture keeps its subject in the centre and the corners empty, because WhatsApp crops a DP to a circle. A tree, a boat or a chair by a window stays recognisable even as a tiny icon in a chat list. Type a few words of your own if you like; they replace the line on the picture."]},
        ],
        "faq": [
            {"q": "Is an alone DP the same as a sad DP?", "a": "No. An alone DP says you are fine on your own; a sad DP says something hurts. Pick the one that matches what you want people to read."},
            {"q": "Can I write my own line on an alone DP?", "a": "Yes. Type under “Add a name or message”; your words replace the line on the picture. Two to five words read best."},
            {"q": "Are there alone DPs for boys and girls?", "a": "Two show a figure from behind: one walking on a beach and one reading under a tree. The rest show a place or an object, so they suit anyone."},
            {"q": "Can I use an alone DP as my WhatsApp status?", "a": "Yes. It is a square 1080 × 1080 image, so it works as a status as well as a profile picture."},
        ],
        "generator": {"heading": "Your space, your words.", "example": "Off the grid."},
        "related": ["dp/sad", "dp/attitude", "motivational-images"],
    },
    {
        "slug": "sankranti-images", "name": "Sankranti Images", "short": "Sankranti",
        "intro": "Kites, tilgul and a sweet start to the harvest season.",
        "card": "Kites, tilgul and harvest wishes", "art": "makar-sankranti-wishes-marathi-tilgul-ghya-god-god-bola",
        "query": "makar sankranti wishes", "h1": "Makar Sankranti Wishes Images",
        "title": "Makar Sankranti Wishes: Marathi, Telugu, Hindi",
        "description": "Makar Sankranti wishes images in Marathi, Telugu, Hindi and English: kites, tilgul, rangoli and sugarcane. Free, or add your own words.",
        "answer": "These Makar Sankranti wishes images are free square pictures for WhatsApp, made for the January harvest festival. There are {count}: {count:mr} in Marathi, {count:te} in Telugu, {count:hi} in Hindi and {count:en} in English, showing kites over rooftops, tilgul on a festive plate, rangoli and muggulu at the door, sugarcane and the paddy harvest. Send one as it is or replace the wording with your own.",
        "language_answer": {"mr": "These are {count} free Makar Sankranti wishes images in Marathi, each with the greeting set as real Marathi text: तिळगूळ घ्या, गोड गोड बोला over tilgul, मकर संक्रांतीच्या हार्दिक शुभेच्छा over a rangoli at the door, and kites over the rooftops and a family terrace. Download one, or type your own words onto it."},
        "language_pages": ["mr"],
        "sections": [
            {"heading": "Tilgul ghya, god god bola", "body": [
                "In Maharashtra the Sankranti greeting comes with a sweet: you hand someone tilgul, made of sesame and jaggery, and say तिळगूळ घ्या, गोड गोड बोला, “take tilgul and speak sweetly”. The Marathi pictures carry that line and others like it, over tilgul, kites and rangoli, so you can send the greeting to people you cannot hand a sweet to."]},
            {"heading": "Sankranti wishes in Telugu and Hindi", "body": [
                "In Andhra Pradesh and Telangana the festival runs over three days, Bhogi, Sankranti and Kanuma, and homes draw muggulu in the courtyard; the Telugu pictures say సంక్రాంతి శుభాకాంక్షలు. In the north it is a kite festival, and the Hindi pictures say मकर संक्रांति की हार्दिक शुभकामनाएं over kites and fields."]},
            {"heading": "Writing your own Sankranti wish", "body": [
                "Open a picture and type under “Add a name or message”. Your words replace the wording on the picture and are set as real text, so Marathi, Telugu and Hindi letters come out correctly. Add your family name, or a line like “Happy Sankranti from all of us”."]},
        ],
        "faq": [
            {"q": "Do you have Makar Sankranti wishes in Marathi?", "a": "Yes. {count:mr} pictures carry Marathi wishes, such as तिळगूळ घ्या, गोड गोड बोला and मकर संक्रांतीच्या हार्दिक शुभेच्छा. The Marathi page shows only those."},
            {"q": "What does तिळगूळ घ्या, गोड गोड बोला mean?", "a": "“Take tilgul and speak sweetly.” It goes with a sesame-and-jaggery sweet, as a wish to start the season on kind words."},
            {"q": "Can I add my name to a Sankranti image?", "a": "Yes. Type the full wish with your name, because your text replaces the wording on the picture."},
            {"q": "Are the Sankranti images free?", "a": "Yes. Download any of them as a 1080 × 1080 PNG for WhatsApp, with no sign-up."},
        ],
        "generator": {"heading": "Send your own Sankranti wish.", "example": "Happy Sankranti from our family"},
        "related": ["pongal-images", "new-year-images", "good-morning-images"],
    },
    {
        "slug": "pongal-images", "name": "Pongal Images", "short": "Pongal",
        "intro": "A pot that boils over, for a year that overflows.",
        "card": "Pongal wishes in Tamil and English", "art": "pongal-wishes-in-tamil-pongalo-pongal-kolam",
        "query": "pongal wishes in tamil", "h1": "Pongal Wishes in Tamil",
        "title": "Pongal Wishes in Tamil: Free Pongal Images",
        "description": "Pongal wishes in Tamil: the pongal pot boiling over, kolam, sugarcane and Mattu Pongal cows, with Tamil greetings. Free, no sign-up.",
        "answer": "These Pongal wishes in Tamil are free square pictures for WhatsApp, for the harvest festival at the start of the Tamil month of Thai. There are {count}: {count:ta} with Tamil greetings such as இனிய பொங்கல் நல்வாழ்த்துக்கள் and பொங்கலோ பொங்கல்!, and {count:en} in English, over a clay pot boiling over, a kolam at dawn, sugarcane, the paddy harvest and cows dressed for Mattu Pongal.",
        "language_pages": [],
        "sections": [
            {"heading": "Why the pongal pot boils over", "body": [
                "Pongal means “boiling over”. On the festival morning, rice, milk and jaggery are cooked in a new clay pot outdoors, and when it froths over the rim the family calls out பொங்கலோ பொங்கல்! as a sign of plenty for the year ahead. Several pictures show that pot, with sugarcane and turmeric beside it."]},
            {"heading": "Four days, four kinds of Pongal wish", "body": [
                "The festival runs over four days: Bhogi, Thai Pongal, Mattu Pongal, when cattle are washed and their horns painted, and Kaanum Pongal, for visiting family. There are pictures for the main day, for Mattu Pongal, for உழவர் திருநாள், the farmers’ festival, and one for the whole family. One carries the saying தை பிறந்தால் வழி பிறக்கும், “when Thai is born, a way will open”."]},
            {"heading": "Typing your own Tamil wish", "body": [
                "Type under “Add a name or message” and your words replace the wording on the picture. Tamil is set as real text, so conjuncts and vowel signs come out correctly at any size. Add a name, a family name, or a line in English if you prefer."]},
        ],
        "faq": [
            {"q": "Do you have Pongal wishes in Tamil?", "a": "Yes. {count:ta} of the {count} pictures are in Tamil, from இனிய பொங்கல் நல்வாழ்த்துக்கள் to மாட்டுப் பொங்கல் நல்வாழ்த்துக்கள்."},
            {"q": "What does பொங்கலோ பொங்கல் mean?", "a": "It is the cheer called out when the pongal pot boils over, roughly “it is boiling over!”, a wish for plenty in the year ahead."},
            {"q": "Is there a Mattu Pongal wishes image?", "a": "Yes. One shows two cows with painted horns and garlands in a village yard, with மாட்டுப் பொங்கல் நல்வாழ்த்துக்கள்."},
            {"q": "Can I download the Pongal images for free?", "a": "Yes. Each is a 1080 × 1080 PNG you can download and send on WhatsApp, with no sign-up."},
        ],
        "generator": {"heading": "Send your own Pongal wish.", "example": "Happy Pongal from our family"},
        "related": ["sankranti-images", "new-year-images", "good-morning-images"],
    },
]

# Existing hubs: copy updates for the new pictures (themes + counts, not every picture).
UPDATES = {
    "good-night-images": {
        "description": "Good night images for WhatsApp: moon and stars, sweet dreams, good night love pictures, lamps and flowers, in English and Malayalam. Free.",
        "answer": "These are good night images to send on WhatsApp at the end of the day. There are {count}, all free square 1080 × 1080 pictures: moons and starry skies over hills, the sea and the backwaters, sweet dreams pictures, good night love pictures for a partner, lamps and flowers, and pictures for family and friends, with five Bible verses and {count:ml} Malayalam pictures. You can replace the words with your own.",
        "language_answer": {"ml": "These are {count} free Malayalam good night images, each with the greeting set as real Malayalam text, usually ശുഭരാത്രി with a second line such as സുഖമായി ഉറങ്ങൂ (“sleep well”) or നിലാവുപോലെ ശാന്തമായ ഉറക്കം (“a sleep as calm as moonlight”): a moon over the backwaters, a houseboat, a lotus pond, a nilavilakku, a cradle by lamplight, jasmine for someone you love, and a Kerala church with a blessing. Download one, or type your own words onto it."},
        "section_insert": {"heading": "Sweet dreams and good night love pictures", "body": [
            "Some pictures say “Sweet dreams” instead, over pastel clouds, fireflies or a teddy bear tucked in, and suit a child or a younger cousin. Others are for a partner: “Good night, love” over two cups and a candle, “Good night, my heart” with a lantern. For a family or friends group there are lines like “Good night, family” and “Same stars, different rooftops.”"]},
        "faq_replace": {"What do the good night pictures say?": "Most say good night in a few words, some to a particular person (“Good night, my love.”, “Good night, Amma.”, “Good night, little one”), some “Sweet dreams”, some with a blessing (“Good night. God bless you.”), five with a Bible verse (Psalm 4:8, Psalm 121:3, Psalm 91:11, Numbers 6:24 and Matthew 11:28), and {count:ml} in Malayalam. Open a picture to see its full wording."},
        "ml_section": "{count:ml} pictures carry a Malayalam good night, most with a second line: സുഖമായി ഉറങ്ങൂ (“sleep well”) over a houseboat on the backwaters, നല്ല സ്വപ്നങ്ങൾ (“sweet dreams”) over a lotus pond, ശുഭരാത്രി അമ്മേ for a mother, ശുഭരാത്രി, കൂട്ടുകാരേ for a friends group, and ശുഭരാത്രി, പ്രിയേ for someone you love. The Malayalam filter above shows only these.",
    },
    "dp/attitude": {
        "answer": "An attitude DP is a profile picture that says something about you without a long status: a bold image and a few confident words. There are {count} here, all free square pictures: a lion lit gold, an eagle over mountains, a chess king, a wolf in the snow, a tiger’s stare, with lines like “Born to stand out.”, “Kings move quietly.” and “Rare, not rude.” You can replace the line with your own.",
        "faq_replace_q": {"Why do the attitude DPs show animals and not people?": ("Why do most attitude DPs show animals or objects?", "A lion, a tiger or a chess king reads instantly at small sizes and does not show your face or anyone else’s. One shows a figure from behind against city lights, with no face visible.")},
        "related_add": ["dp/alone", "dp/sad"],
    },
    "dp": {"related_add": ["dp/sad", "dp/alone"]},
}


def clean_scene(prompt: str) -> str:
    """The first sentence of a picture's `about`: its scene, minus the prompt-only framing."""
    s = prompt.split(" The sky or background fills")[0].split(" Profile-picture composition")[0]
    s = s.replace(" with no badges or logos", "").removeprefix("Photograph: ").replace(" Only geometric and floral patterns.", "")
    s = re.sub(r",[^,.]*\b(frame|lower third|lower half|centre|center|top stays|no people|not visible|no brand|no screen visible)\b[^,.]*", "", s)
    s = " ".join(x for x in re.split(r"(?<=\.) ", s) if not re.search(r"\b(no|without) (letters|text|people|faces)\b|plain colours|only geometric", x, re.I))
    s = re.sub(r"\s+", " ", s).strip().rstrip(".") + "."
    return s[0].upper() + s[1:]


def q(t: str) -> str:
    return f"“{t}”"


def picture(r: dict) -> dict:
    stem = r["filename"].removesuffix(".webp")
    hub = r["page_url"].split("lamill.pics/", 1)[1].rstrip("/").rsplit("/", 1)[0]
    lang = r["language"]
    text, sub = r["overlay_text"].replace(" / ", "\n"), r["subtitle"]
    one = text.replace("\n", " ")
    prefix, phrase = HUB[hub]
    lname = LANG_NAME.get(lang)
    # Page title = h1 + " — LaMill Pics" must stay ≤ 60, so h1 ≤ 46: first candidate that fits.
    short = {"sankranti-images": "Sankranti", "pongal-images": "Pongal", "good-night-images": "Good Night"}.get(hub, prefix)
    cap = r["caption"]
    tries = ([f"{prefix} in {lname}: {cap}", f"{short} Wishes in {lname}: {cap}", f"{lname} {short}: {cap}"] if lname and hub != "good-night-images"
             else [f"Malayalam {prefix}: {cap}", f"Malayalam {short}: {cap}"] if lname else [f"{prefix}: {cap}"]) + [f"{short}: {cap}"]
    h1 = next(t for t in tries if len(t) <= 46)
    words = q(one) + (f" with {q(sub)} under it" if sub else "")
    meaning = ""
    if lang != "en" and r["english_meaning"]:
        parts = [m.strip() for m in r["english_meaning"].split("|")]
        meaning = f" ({'; '.join(parts)})"
    desc = f"{r['alt_text']}, with {q(one)}{' and ' + q(sub) if sub else ''}. A free {phrase}."
    if len(desc) > 155:
        desc = f"{r['alt_text']}, with {q(one)}. A free {phrase}."
    if len(desc) > 155:
        desc = f"{r['alt_text']}. A free {phrase}."
    assert len(desc) <= 155, (stem, len(desc))
    lead = f"In {lname}: " if lname else "The words: "
    about = f"{clean_scene(r['prompt'])} {lead}{words}{meaning}. {USE[hub]}"
    desc, about = (re.sub(r"([.!?])”\.", r"\1”", t) for t in (desc, about))
    p = {"id": stem, "slug": stem, "category": hub, "language": lang, "status": "live", "art": stem,
         "title": r["caption"], "text": text}
    if sub:
        p["subtitle"] = sub
    p["tone"] = r["tone"]
    if r.get("placement"):
        p["placement"] = r["placement"]
    p.update({"alt": r["alt_text"], "caption": r["caption"], "h1": h1, "description": desc, "about": about})
    return p


def main() -> None:
    g = json.loads(GALLERY.read_text())
    ph = json.loads(PLACEHOLDERS.read_text())
    rows = list(csv.DictReader(CSV.open(encoding="utf-8")))
    approved = [r for r in rows if r["publish"] == "yes"]
    for r in approved:
        assert r["source_ref"], f"publish=yes without source_ref: {r['filename']}"
        stem = r["filename"].removesuffix(".webp")
        assert (ROOT / "src/assets" / f"{stem}.jpg").exists(), f"not composed: {stem}"
    wave = {r["filename"].removesuffix(".webp") for r in rows}
    g["pictures"] = [p for p in g["pictures"] if p["slug"] not in wave]

    cats = {c["slug"]: c for c in g["categories"]}
    for c in NEW_CATEGORIES:
        if c["slug"] not in cats:
            g["categories"].append({**c, "target": 0})
        else:
            cats[c["slug"]].update(c)
    cats = {c["slug"]: c for c in g["categories"]}
    for slug, u in UPDATES.items():
        c = cats[slug]
        for k in ("description", "answer", "language_answer"):
            if k in u:
                c[k] = u[k]
        if "section_insert" in u and all(s["heading"] != u["section_insert"]["heading"] for s in c["sections"]):
            c["sections"].insert(1, u["section_insert"])
        if "ml_section" in u:
            for s in c["sections"]:
                if s["heading"] == "Malayalam good night images":
                    s["body"] = [u["ml_section"]]
        for f in c["faq"]:
            if f["q"] in u.get("faq_replace", {}):
                f["a"] = u["faq_replace"][f["q"]]
            if f["q"] in u.get("faq_replace_q", {}):
                f["q"], f["a"] = u["faq_replace_q"][f["q"]]
        for s in u.get("related_add", []):
            if s not in c["related"]:
                c["related"].append(s)

    new = [picture(r) for r in approved]
    g["pictures"].extend(new)

    # Targets: live + placeholders = target; new pictures use up placeholder slots first.
    for slug in {p["category"] for p in new} | {c["slug"] for c in NEW_CATEGORIES}:
        c = cats[slug]
        live = sum(p["category"] == slug for p in g["pictures"])
        slots = [p for p in ph["pictures"] if p["category"] == slug]
        keep = max(0, c["target"] - live)
        drop = {id(p) for p in slots[keep:]}
        ph["pictures"] = [p for p in ph["pictures"] if id(p) not in drop]
        c["target"] = live + min(keep, len(slots))
    # A hub with no approved art keeps no category entry (it would be an empty noindex page).
    live_cats = {p["category"] for p in g["pictures"]}
    g["categories"] = [c for c in g["categories"] if c["slug"] in live_cats or c["slug"] not in {n["slug"] for n in NEW_CATEGORIES}]
    for c in g["categories"]:
        c["related"] = [s for s in c["related"] if s in {x["slug"] for x in g["categories"]}]

    slugs = [p["slug"] for p in g["pictures"]]
    assert len(slugs) == len(set(slugs))
    GALLERY.write_text(json.dumps(g, indent=2, ensure_ascii=False) + "\n")
    PLACEHOLDERS.write_text(json.dumps(ph, indent=1, ensure_ascii=False) + "\n")
    print(f"✓ {len(new)} approved pictures in gallery.json; {len(rows) - len(approved)} rows held at publish=no", file=sys.stderr)


if __name__ == "__main__":
    main()
