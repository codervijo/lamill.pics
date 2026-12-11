# Growth Log — lamill.pics

> **What this file is for:** an honest, append-only log of growth experiments
> on this site — what was tried, what was measured, what happened. The data
> source is GSC; this file narrates *why*. Future-you (or future-Claude)
> reads this when deciding what to try next, both on this site and on
> related sister sites.

## How to use this (workflow — re-read this when you forget)

**Add an entry whenever you do something growth-relevant.** That includes:
shipping new content, structural SEO changes (sitemap, schema, redirects,
internal linking), tech changes that affect crawl/indexing, marketing
pushes, backlink campaigns. *Not* every code commit — just things you'd
want to point at when GSC numbers move (or fail to).

**Each entry is a hypothesis you can be wrong about.** Commit to a
measurable KPI and an observation window before acting — otherwise "did
this work?" is just a feeling.

### Lifecycle of one entry

1. **Day of action** — append a new dated H2 with `Status: active`, the
   hypothesis, the KPI you'll watch, current baseline numbers, what you
   did, and the date to review (default: today + 28 days, matching GSC's
   reporting window).
2. **Review day** — pull current GSC numbers, compute delta vs baseline.
   Fill in **Result** and **Learning**. Set **Status** to `shipped` (worked,
   keep going), `failed` (didn't pay off, abandon), or extend the review
   another window if results are ambiguous.
3. **Never rewrite older entries.** Wrong hypotheses are the most valuable
   data — they tell you what NOT to repeat on the next site. Append, don't
   edit.

### Where to get the numbers

```bash
cd ~/work/projects/sites/portfolio && make run ARGS="gsc sync"
```

Then read the row for `lamill.pics`. Or pull from
https://search.google.com/search-console directly.

### Format

```
## YYYY-MM-DD — <one-line hypothesis or action>
- **Status:** active | testing | shipped | failed | abandoned
- **Hypothesis:** <what you're betting will work — only on initial / new-bet entries>
- **KPI:** <what GSC metric / query / page>
- **Baseline:** <numbers at start>
- **Action:** <what was done; 1-2 lines>
- **Result:** <numbers after window; "TBD — review YYYY-MM-DD" until then>
- **Learning:** <why it worked / didn't; what to try next; "TBD" until reviewed>
```

---

## 2026-10-06 — Search demand for ready-made DP and greeting images is enormous and…
- **Status:** shipped (search leg) — conversion leg unmeasured, re-review once GA is live
- **Hypothesis:** Search demand for ready-made DP and greeting images is enormous and served by weak sites (KD 0 on queries like "dp for whatsapp," "islamic dp," "attitude dp" and "good morning images"), while create-intent queries like "happy birthday cake with name" and "birthday wishes with photo" are also low-difficulty. A site with a steady supply of original, well-typeset, multilingual images, each one personalizable in a single tap, can outrank existing galleries and convert some browsers into creators. Growth comes from Google and Google Images first, then from WhatsApp shares of personalized images, especially group icons and occasion wishes seen by whole groups. The hypothesis fails if pages aren't indexed or impressions stay flat after 6 weeks, or if under 3% of visitors personalize or generate. That would make this a pure ad-supported gallery rather than a product.
- **KPI:** any GSC traffic — clicks, impressions, indexed-page count
- **Baseline:** 0 clicks / 0 impressions (just deployed)
- **Action:** project scaffolded via `portfolio new bootstrap`; first deploy pending. After deploy: verify in GSC as `sc-domain:lamill.pics` and submit the sitemap.
- **Result:** (reviewed 2026-11-06; GSC 28d window 2026-10-06 → 2026-11-03) Web: 1,238 impressions, 4 clicks, avg position 6.1. **Image search: 5,754 impressions, 7 clicks, avg position 47.2** — 4.6× the web figure, and not counted by `portfolio project seo` (web-only). 8/10 inspected URLs indexed; 44 URLs in the sitemap. 723 of 1,238 web impressions are from India. Conversion KPI (≥ 3% personalize) **not measurable**: `PUBLIC_GA_ID` is unset, no GA tag on the live site.
- **Learning:** The search half holds: pages get indexed and impressions grew from 0 with no backlinks. Demand showed up where KD is low, not on the head terms: web impressions come from long-tail Christian and Malayalam good-morning queries ("christian good morning images" 60, "സുപ്രഭാതം ചിത്രങ്ങള് മലയാളം" 46, "good morning amma images" 29 at pos 1.7). Image search is the bigger channel but sits at page 4–5 (pos ~45); `/dp/couple/` (1,399) and the Islamic picture page (1,141) lead it. The product half can't be judged until GA is on. CTR (0.3% web) is the next lever after impressions.

## 2026-10-06 — Stable image URLs + per-image landing pages get gallery images indexed in Google Images
- **Status:** active
- **Hypothesis:** Hashed `/_astro/*.webp` URLs changed every rebuild, so Google Images never kept an image. With stable `/images/<category>/<slug>.webp` URLs, one picture page per image (ImageObject + BreadcrumbList schema), and an image sitemap, the images and picture pages get indexed and start drawing Google Images impressions.
- **KPI:** GSC indexed-page count (target: the 14 picture pages); GSC impressions with search type = Image; CHECK_147 indexed ratio
- **Baseline:** 0/10 top URLs indexed (CHECK_147, 2026-10-06); 0 impressions
- **Action:** v1.B–v1.E (PRD): stable image paths, 14 picture pages, JPEG og:image, `<image:image>` sitemap entries, crawlable language-filter links, analytics events.
- **Result:** (reviewed 2026-11-06; GSC 28d to 2026-11-03) Indexed ratio 0/10 → 8/10 inspected URLs. Image search: 5,754 impressions, 7 clicks, avg position 47.2, across 16 pages — 12 of them picture pages. Top image pages: `/dp/couple/` 1,399, `/dp/islamic/islamic-dp-peace-begins-with-faith/` 1,141, `/good-morning-images/good-morning-flowers-fresh-start/` 837, `/dp/friends/friends-group-dp-our-kind-of-crazy/` 517, `/dp/english/` 500. Still `discovered_not_indexed`: `/birthday-wishes/` and `/birthday-wishes/happy-birthday-wishes-flowers/`.
- **Learning:** Worked. Stable URLs + per-picture pages put images into Google Images within 4 weeks, and single pictures (not just category pages) pull image impressions. Position ~45 means page 4–5 of image results: impressions are real but clicks need better rank. More pictures on the queries already drawing image impressions (couple / family group DP) is the obvious next bet. `/birthday-wishes/` is the one cluster Google hasn't crawled — worth a home-page link check.

## 2026-10-11 — Page-specific copy and FAQ get the thin gallery pages crawled, indexed and shown
- **Status:** shipped
- **Hypothesis:** The 24 indexable pages were thin and templated (68–147 words, captions as H1s, one shared generator heading, the tagline reused as meta description, no FAQ), which is a likely reason 4 of the 10 inspected URLs sat at "discovered, not indexed". Giving every category a query-led H1, a direct answer, its own sections and FAQ (with `FAQPage` / `CollectionPage` / `BreadcrumbList` schema), and every picture page its own heading, description and paragraph, gets the remaining pages indexed and starts impressions on the category queries. It fails if the indexed ratio and impressions are unchanged at review.
- **KPI:** GSC indexed ratio of the top-10 inspected URLs; 28d impressions and clicks; impressions on `good morning images`, `dp for whatsapp`, `friends group dp`, `couple dp`, `islamic dp`, `birthday wishes with name`
- **Baseline:** 6/10 inspected URLs indexed; 3 impressions, 0 clicks (GSC 28d, `portfolio project seo`, 2026-10-11)
- **Action:** v1.G (PRD). Category pages 94–147 → 384–665 words; picture pages 68–74 → 147–166. Target queries came from operator-authored sources (`lamill.toml`, this log, `AI_AGENTS.md`), with no fresh volume/KD pull; three categories have no query on record. Same day: `www.lamill.pics` 522 → 301 to the apex.
- **Result:** (reviewed 2026-12-10, late; GSC 28d 2026-10-12 → 11-08, pulled 2026-12-10) Indexed ratio 6/10 → 8/10 inspected URLs (portfolio snapshot 2026-11-06; still 8/10 on 2026-12-10). Web 1,451 impressions, 5 clicks, avg pos 6.1; image 6,796 impressions, 8 clicks, pos 47.5. The "3 impressions" baseline was understated by GSC's reporting lag: the same API now shows 529 web impressions for 09-23 → 10-20. Target queries (impressions of queries containing the phrase, web / image): `good morning images` 293 / 696, `dp for whatsapp` 9 / 664, `couple dp` 2 / 522, `islamic dp` 0 / 133, `friends group dp` 0 / 4, `birthday wishes with name` 0 / 0. `/birthday-wishes/` is still `discovered_not_indexed` on 2026-12-10. Now (28d to 12-09): web 2,804 / 23 clicks, image 6,455 / 4.
- **Learning:** Mostly worked, but not isolated: v1.B–v1.E's stable image URLs were indexing in the same window, so the copy's own share of the jump is unknown. Web impressions came from long-tail variants at position ~6 (e.g. `christian good morning images`), not from the head terms the H1s named; head terms show up only in image search at page 4–5. Copy did not get `/birthday-wishes/` crawled in 2 months, which matches the fleet lesson that crawl priority, not page quality, holds back "discovered" URLs. Unique copy per page stays the standard (the tests now enforce it).


## 2026-10-21 — More pictures per page (v1.H pilot) lifts impressions and indexes /dp/attitude/
- **Status:** shipped
- **Hypothesis:** Impressions are capped by how few pictures and indexable URLs the site has (24 URLs, 14 pictures). Adding original pictures, and art to the one art-less category, adds image-search surface and gets `/dp/attitude/` indexed. If this pilot moves impressions, scale v1.H toward 30–60 pictures per category. It fails if the 5 new picture pages and `/dp/attitude/` are not indexed, or impressions do not grow faster than the pre-pilot trend, by review.
- **KPI:** GSC 28d impressions (total and search type = Image); indexing of `/dp/attitude/` and the 5 new picture pages; impressions on `attitude dp`
- **Baseline:** 312 impressions, 0 clicks, avg position 6.3 (GSC 28d, `portfolio project seo`, 2026-10-20); 6/10 inspected URLs indexed; `/dp/attitude/` was `noindex`
- **Action:** v1.H pilot (`2cfdd51`, live 2026-10-21): 5 new pictures (lion attitude DP, friends at sunset, strawberry cake, Malayalam nilavilakku, mosque at dusk), `/dp/attitude/` indexable with full copy + FAQ. 19 pictures, 30 sitemap-listed pages.
- **Result:** (reviewed 2026-12-10, late; GSC 28d 2026-10-22 → 11-18 vs the pre-pilot 28d 09-23 → 10-20, both pulled 2026-12-10) Web 529 → 1,587 impressions (clicks 0 → 9, pos 6.1 → 6.4); image 1,661 → 7,029 (clicks 0 → 8, pos 45.7 → 48.0). All 5 new picture pages `Submitted and indexed` (crawled 10-22 to 11-17). `/dp/attitude/` ✗ still "Excluded by ‘noindex’ tag", last crawled 2026-10-08, before the pilot; live page is `index, follow` and in the sitemap. `attitude dp` queries: 0 in the review window; 7 image impressions in the 28d to 12-09 (`attitude lion dp for whatsapp` 6, pos 52), landing on the lion picture page.
- **Learning:** Partly worked. New picture pages index within days to 4 weeks and draw image impressions, so the pilot's call to scale v1.H stood (batches 3–4 followed). Impressions grew 3–4×, but the site was still in its first indexing ramp, so "faster than the pre-pilot trend" can't be shown. The `/dp/attitude/` fail is a recrawl gap: Google saw `noindex` once on 10-08 and hasn't returned in 2 months despite sitemap + internal links. A page that launches `noindex` can stay stuck after the tag is lifted; next step is a manual URL Inspection → Request indexing.

## 2026-11-16 — Image-search impressions fell ~30% from the late-October peak (diagnosis, no action yet)
- **Status:** active
- **KPI:** GSC image-search impressions (10-day windows); `/dp/couple/` image impressions and position on `couple dp for whatsapp`; `/dp/islamic/islamic-dp-peace-begins-with-faith/` image impressions
- **Baseline:** image search 3,156 impressions (2026-10-24 → 11-02) → 2,209 (11-05 → 11-14). Daily peak ~400 around 10-29, ~180 by 11-14 (GSC Performance, 3 months: 8.19K impressions, 8 clicks, pos 47.4). Sitemap fine: `sitemap-index.xml` read 2026-11-08, 79 URLs + 171 images; the losing pages are all still `Submitted and indexed` with self-canonical.
- **Action:** none; diagnosis only. No deploys between 10-22 and 11-05, so the drops weren't caused by a site change. Three components:
  - `/dp/english/` 500 → 0: a burst of ~100/day 10-25 → 10-30, 0 from 10-31; last crawled 10-25. Its canonical was pointed to `/dp/` on 11-07 (`9037e77`), after the drop, so that change keeps it gone but didn't cause it.
  - `/dp/couple/` 667 → 246: couple queries ~50/day → <10/day from 11-03; position ~45 → 50–80. `couple dp for whatsapp` 177 → 1 (KD 10, the v1.I target). Batch 3's 4 couple pictures (11-06) haven't reversed it.
  - Islamic DP queries ~150 → ~0 (`alhamdulillah dp for whatsapp`, `allah in english dp`, `islamic dp for whatsapp in english`); Pakistan 518 → 249, Sri Lanka 252 → 56.
- **Result:** TBD — review 2026-12-14
- **Learning:** TBD. At an average position of ~45 (page 4–5) a few places of slippage cut image impressions sharply. Why Google dropped these rankings is unknown; Google-side change or competitor pages are plausible but unverified. Watch whether v1.I's `couple dp for whatsapp` targeting recovers the couple cluster.

## 2026-12-10 — Seasonal Christmas + New Year pages (v1.I) catch December demand on low-KD queries
- **Status:** active
- **Hypothesis:** Two new categories with 24 original pictures (12 each, 3 Malayalam per category), targeted at KD ≤ 20 seasonal queries from the 2026-12-03 keyword pull, get crawled and indexed before 12-25 / 01-01 and draw web and image impressions on those queries. It fails if neither category page is indexed by 12-24, or the seasonal queries show no impressions by review.
- **KPI:** indexing of `/christmas-images/`, `/new-year-images/` and their 24 picture pages; GSC impressions (web + image) on `christmas status for whatsapp`, `christmas and new year images`, `christmas images malayalam`, `new year wishes pictures`; 28d total impressions
- **Baseline:** 0 impressions on any Christmas / New Year query (GSC 28d to 2026-12-09, web and image). Site 28d: web 2,824 impressions / 20 clicks, image 6,585 / 4; 79 sitemap URLs, 91 pictures.
- **Action:** v1.I (PRD). Copy + spec in `d668544`; art composed from cached nano-banana-pro renders (24 × $0.15 generated 2026-12-03, re-composed for $0). 26 new sitemap URLs. Home answer links both categories. Live date = push date (not yet pushed 2026-12-10).
- **Result:** TBD — review 2027-01-07
- **Learning:** TBD

## 2026-12-11 — Low-KD sub-pages and heading retargets (v1.J) add queries the head-term pages can't win
- **Status:** active
- **Hypothesis:** Category headings aimed at KD 61–98 head terms (`couple dp`, `attitude dp`, `birthday wishes with name`) rank only on long-tail variants. Retargeting them to KD ≤ 20 variants, and adding sub-pages with their own copy for KD 10–19 queries (`christian good night images`, `family group dp`, `good morning amma images`, `malayalam good night images`), earns impressions on those queries within 4 weeks. It fails if the 3 new sub-pages and `/good-night-images/malayalam/` aren't indexed by review, or the target queries still show 0 impressions.
- **KPI:** indexing of `/christian/good-night/`, `/dp/family-group/`, `/good-morning-images/amma/`, `/good-night-images/malayalam/`; GSC impressions (web + image) on queries containing `christian good night`, `family group dp`, `good morning amma`, `malayalam good night` / `good night malayalam`, `happy birthday with name`, `attitude dp for whatsapp`, `couple dp for whatsapp`, `good morning with name`
- **Baseline:** (GSC 28d 2026-11-11 → 12-08, web / image) `couple dp for whatsapp` 68 / 111, `family group dp` 2 / 37, `good morning amma` 5 / 7; all other target phrases 0 / 0. 105 sitemap URLs, 112 pictures after v1.I.
- **Action:** v1.J (PRD). Retargets: `/dp/couple/` and `/dp/attitude/` H1 → "… for WhatsApp", `/birthday-wishes/` H1 + title → "Happy Birthday with Name", `/good-morning-images/` title → "… with Name", `query` on `/christian/good-morning/`. 21 new pictures ($3.60: 24 renders × $0.15, incl. 3 re-rolls) and reuse via `also_in`: `/christian/good-night/` 9, `/dp/family-group/` 7, `/good-morning-images/amma/` 7, Malayalam good night 7 → `/good-night-images/malayalam/`. Sitemap 105 → 130 URLs. Live date = push date.
- **Result:** TBD — review 2027-01-08
- **Learning:** TBD

## 2026-12-11 — One landing page set per image (v1.J test) lifts image-search position
- **Status:** active
- **Hypothesis:** Each gallery image's full-size URL was embedded on up to ~10 pages (its category, hub, `also_in` pages, picture page, related strips, home), splitting the signals Google Images uses to rank it and pick a landing page. Showing a 540 px thumbnail everywhere except the image's own category, language and picture pages moves treatment images' average image-search position up relative to control. It fails if the treatment-vs-control position gap doesn't narrow by review (treatment was already better at baseline, so the comparison is the change in each, not the levels).
- **KPI:** GSC image-search impressions and impression-weighted avg position for treatment vs control landing pages (control = pages under `/dp/couple/` and `/good-morning-images/` except `/amma/`; treatment = all other pages), 28d windows
- **Baseline:** (GSC image, 2026-11-11 → 12-08) control 9 pages, 4,759 impressions, 4 clicks, pos 50.3; treatment 8 pages, 2,569 impressions, 0 clicks, pos 35.9.
- **Action:** v1.J: `THUMB_CONTROL` / `landsOn` in `catalog.ts`; 89 thumbnails written at build under `/images/thumbs/`; category/collection schema and image sitemap list only landing pages per image; test asserts no treatment full-size URL off its landing pages. Confounds: v1.J sub-pages and the Christmas season ship in the same window.
- **Result:** TBD — review 2027-01-08
- **Learning:** TBD
