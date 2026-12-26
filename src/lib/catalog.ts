// Pure gallery catalog — no asset imports, so astro.config.mjs (sitemap) and
// tests can load it. Gallery images are served from stable, hash-free URLs
// (/images/<category>/<slug>.webp, files under public/images/) so Google Images
// keeps the same URL across rebuilds. Site assets stay Astro-hashed.
import data from '../data/gallery.json';

export const SITE = 'https://lamill.pics';

export type Language = 'en' | 'ml' | 'hi' | 'ar' | 'mr' | 'ta' | 'te';
export type Status = 'live' | 'placeholder';
export type CatalogPicture = {
 id: string; slug: string; category: string; also_in?: string[]; language: Language; status: Status;
 art: string; title: string; text: string; subtitle?: string; tone: 'light' | 'dark'; placement?: 'top' | 'bottom' | 'circle';
 alt?: string; caption?: string;
 // Picture page copy (v1.G): query-led heading, its own meta description, and a paragraph about this picture.
 h1: string; description: string; about: string;
};
export type Faq = { q: string; a: string };
export type CopySection = { heading: string; body: string[] };
export type CatalogCategory = {
 slug: string; name: string; short: string; intro: string; card: string; target: number; art: string;
 // Page copy (v1.G). `query` is the operator-supplied target query (null = none validated yet);
 // `h1` leads with it, `title`/`description` are written for the SERP, the rest is on-page prose.
 query: string | null; h1: string; title: string; description: string; answer: string;
 sections: CopySection[]; faq: Faq[]; generator: { heading: string; example: string }; related: string[];
 // Own intro for a /<category>/<language>/ page; without one it shows the category's `answer`.
 language_answer?: Partial<Record<Language, string>>;
 // v1.K: when set, only these languages get a /<category>/<language>/ page, and the
 // other language filters are in-page buttons, not ?lang= links.
 language_pages?: Language[];
};
// Placeholders are data-only until art exists: never rendered, no picture page, not in the sitemap.
export const catalogPictures = (data.pictures as CatalogPicture[]).filter(p => p.status === 'live');

export const imagePath = (p: { category: string; slug: string }) => `/images/${p.category}/${p.slug}.webp`;
// JPEG twin of every gallery WebP, written at build time (astro.config.mjs) —
// og:image for WhatsApp previews and the no-JS 1080×1080 download.
export const jpegPath = (p: { category: string; slug: string }) => `/images/${p.category}/${p.slug}.jpg`;
// v1.J image-position test (docs/growth.md 2026-12-11): a "treatment" picture shows its
// full-size URL only on the pages that land it — its own category, language and picture
// page. Everywhere else (hubs, also_in pages, related strips, home) it shows a 540 px
// thumbnail, so Google sees one set of pages per image. Control categories keep the
// full-size image everywhere, for comparison.
export const THUMB_CONTROL = new Set(['dp/couple', 'good-morning-images']);
export const THUMB_SIZE = 540;
export const hasThumb = (p: { category: string }) => !THUMB_CONTROL.has(p.category);
export const thumbPath = (p: { category: string; slug: string }) => `/images/thumbs/${p.category}/${p.slug}.webp`;
/** Whether a page whose own category is `pageCategory` lands this picture (shows the full-size image). */
export const landsOn = (p: { category: string }, pageCategory?: string) => !hasThumb(p) || p.category === pageCategory;
export const picturePath = (p: { category: string; slug: string }) => `/${p.category}/${p.slug}/`;
export const categoryPath = (slug: string) => `/${slug}/`;

// A category also shows its children's pictures (/dp/ hub ⊇ /dp/friends/ …).
export const inCategory = (p: CatalogPicture, slug: string) => p.category === slug || p.category.startsWith(`${slug}/`) || !!p.also_in?.includes(slug);
// Own pictures (and children's) first, then pictures borrowed via `also_in`, so a hub leads
// with — and takes its og:image from — its own art.
export const categoryPictures = (slug: string) => {
 const all = catalogPictures.filter(p => inCategory(p, slug));
 const borrowed = (p: CatalogPicture) => p.category !== slug && !p.category.startsWith(`${slug}/`);
 return [...all.filter(p => !borrowed(p)), ...all.filter(borrowed)];
};

// Picture counts in copy come from the data, never typed: `{count}` is the number of
// pictures on that page, `{count:ml}` the number in one language. Resolved once, here.
const fillCounts = (text: string, slug: string, only?: Language) => text.replace(/\{count(?::(\w+))?\}/g, (_, l?: string) => {
 const lang = l ?? only;
 return String(categoryPictures(slug).filter(p => !lang || p.language === lang).length);
});
const fillDeep = <T,>(v: T, slug: string): T => typeof v === 'string' ? fillCounts(v, slug) as T
 : Array.isArray(v) ? v.map(x => fillDeep(x, slug)) as T
 : v && typeof v === 'object' ? Object.fromEntries(Object.entries(v).map(([k, x]) => [k, k === 'language_answer' ? x : fillDeep(x, slug)])) as T : v;
export const catalogCategories = (data.categories as CatalogCategory[]).map(c => {
 const filled = fillDeep(c, c.slug);
 if (c.language_answer) filled.language_answer = Object.fromEntries(Object.entries(c.language_answer)
  .map(([l, t]) => [l, fillCounts(t!, c.slug, l as Language)]));
 return filled;
});
// A category with no live art (own or children) is thin: noindex + out of the sitemap until it has some.
export const emptyCategoryPaths = () => new Set(catalogCategories.filter(c => categoryPictures(c.slug).length === 0).map(c => categoryPath(c.slug)));

// Alt/caption default to data the operator already approved (title + the
// picture's own words); set `alt` / `caption` in gallery.json to override.
const oneLine = (t: string) => t.replace(/\s*\n\s*/g, ' ');
export const altText = (p: CatalogPicture) => p.alt ?? `${p.title}: “${oneLine(p.text)}${p.subtitle ? ` — ${p.subtitle}` : ''}”`;
export const captionText = (p: CatalogPicture) => p.caption ?? p.title;

export const LANGUAGES: Record<Language, { name: string; slug: string }> = {
 en: { name: 'English', slug: 'english' }, ml: { name: 'Malayalam', slug: 'malayalam' }, hi: { name: 'Hindi', slug: 'hindi' }, ar: { name: 'Arabic', slug: 'arabic' },
 mr: { name: 'Marathi', slug: 'marathi' }, ta: { name: 'Tamil', slug: 'tamil' }, te: { name: 'Telugu', slug: 'telugu' },
};

// A language gets its own static page (/<category>/<language>/) only once it has
// enough real pictures to not be thin. Below that, the filter is in-page only.
export const MIN_LANGUAGE_PAGE = 6;
export const categoryLanguages = (slug: string): Language[] =>
 (Object.keys(LANGUAGES) as Language[]).filter(l => categoryPictures(slug).some(p => p.language === l));
export const languagePages = (slug: string): Language[] =>
 categoryLanguages(slug).filter(l => categoryPictures(slug).filter(p => p.language === l).length >= MIN_LANGUAGE_PAGE)
  .filter(l => categoryBySlug(slug)?.language_pages?.includes(l) ?? true);
export const languagePath = (slug: string, l: Language) => `/${slug}/${LANGUAGES[l].slug}/`;
// English is the default, not a search modifier: an English language page
// repeats its category's copy, so it canonicalises to the category and stays
// out of the sitemap (operator decision 2026-11-07; own copy per language page
// is v1.K). Other languages ("… malayalam") are real queries and keep their own.
export const ownCanonical = (l: Language) => l !== 'en';
export const nonCanonicalLanguagePaths = () => new Set(catalogCategories.flatMap(c =>
 languagePages(c.slug).filter(l => !ownCanonical(l)).map(l => languagePath(c.slug, l))));

export const BRAND = 'LaMill Pics';
export const pageTitle = (t: string) => `${t} — ${BRAND}`;
export const categoryBySlug = (slug: string) => catalogCategories.find(c => c.slug === slug);
/** Parent hub of a nested category (/dp/friends/ → /dp/), if that hub exists. */
export const parentCategory = (slug: string) => slug.includes('/') ? categoryBySlug(slug.slice(0, slug.lastIndexOf('/'))) : undefined;
/** Topical neighbours: the parent hub first, then the category's own `related` list. */
export function relatedCategories(slug: string): CatalogCategory[] {
 const parent = parentCategory(slug);
 const slugs = [...(parent ? [parent.slug] : []), ...(categoryBySlug(slug)?.related ?? [])];
 return [...new Set(slugs)].filter(s => s !== slug).map(s => categoryBySlug(s)!);
}

/** Same category first, then its cluster (/dp/*), then related categories, then the rest; never the picture itself. */
export function relatedPictures(p: CatalogPicture, n = 6): CatalogPicture[] {
 const rest = catalogPictures.filter(x => x.id !== p.id);
 const top = (slug: string) => slug.split('/')[0];
 const related = relatedCategories(p.category).map(c => c.slug);
 const rank = (x: CatalogPicture) => inCategory(x, p.category) ? 0
  : x.category.includes('/') && top(x.category) === top(p.category) ? 1
  : related.some(slug => inCategory(x, slug)) ? 2 + related.findIndex(slug => inCategory(x, slug)) : 99;
 return rest.map((x, i) => ({ x, i, r: rank(x) })).sort((a, b) => a.r - b.r || a.i - b.i).slice(0, n).map(e => e.x);
}

/** Picture pages share URL space with categories (/dp/<pic>/ vs /dp/friends/)
 *  and future language pages (/<category>/malayalam/). Fail loudly on overlap. */
export function assertNoPathCollisions(): void {
 const reserved = new Set<string>(catalogCategories.map(c => categoryPath(c.slug)));
 for (const c of catalogCategories) for (const l of Object.values(LANGUAGES)) reserved.add(`/${c.slug}/${l.slug}/`);
 const seen = new Set<string>();
 for (const p of catalogPictures) {
  const path = picturePath(p);
  if (reserved.has(path)) throw new Error(`gallery.json: picture "${p.id}" path ${path} collides with a category/language page`);
  if (seen.has(path)) throw new Error(`gallery.json: duplicate picture path ${path}`);
  seen.add(path);
 }
}

/** Absolute image URLs per page path, for the image sitemap. */
export function sitemapImages(): Map<string, string[]> {
 const map = new Map<string, string[]>();
 for (const c of catalogCategories) map.set(categoryPath(c.slug), categoryPictures(c.slug).filter(p => landsOn(p, c.slug)).map(p => SITE + imagePath(p)));
 for (const c of catalogCategories) for (const l of languagePages(c.slug).filter(ownCanonical)) map.set(languagePath(c.slug, l), categoryPictures(c.slug).filter(p => p.language === l && landsOn(p, c.slug)).map(p => SITE + imagePath(p)));
 for (const p of catalogPictures) map.set(picturePath(p), [SITE + imagePath(p)]);
 return map;
}

export const galleryImageFiles = () => catalogPictures.map(p => ({ webp: imagePath(p), jpeg: jpegPath(p), thumb: hasThumb(p) ? thumbPath(p) : undefined }));
