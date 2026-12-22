/* Flux RSS du blog et sitemap du site entier. */
import { publishedPosts, postHref, blogHref } from "./blog";
import { films, availKinds } from "./films";
import { href } from "./i18n";
import { countrySlug, type Lang } from "./logic";

const SITE = "https://aroundtheworld.morain.fr";
const abs = (p: string) => new URL(p, SITE).href;
const x = (s: string) => s.replace(/[<>&'"]/g, (c) => ({ "<": "&lt;", ">": "&gt;", "&": "&amp;", "'": "&apos;", '"': "&quot;" })[c]!);
const xml = (body: string) => new Response(body, { headers: { "Content-Type": "application/xml; charset=utf-8" } });

export async function rss(lang: Lang) {
  const posts = await publishedPosts(lang);
  const fr = lang === "fr";
  const items = posts.map((p) => `<item><title>${x(p.data.h1 || p.data.title)}</title><link>${abs(postHref(p))}</link><guid>${abs(postHref(p))}</guid><pubDate>${p.data.date.toUTCString()}</pubDate><description>${x(p.data.description)}</description></item>`).join("");
  return xml(`<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>${fr ? "Around the World, le journal" : "Around the World, the journal"}</title><link>${abs(blogHref(lang))}</link><description>${fr ? "Ce que chaque pays regarde et lit vraiment." : "What every country actually watches and reads."}</description><language>${lang}</language>${items}</channel></rss>`);
}

interface Url { fr: string; en: string; lastmod?: string }

export async function sitemap() {
  const pairs: Url[] = [
    { fr: href("fr"), en: href("en") },
    { fr: href("fr", "catalogue/"), en: href("en", "catalogue/") },
    { fr: href("fr", "methode/"), en: href("en", "methode/") },
    { fr: href("fr", "soutenir/"), en: href("en", "support/") },
    { fr: blogHref("fr"), en: blogHref("en") },
    ...films.filter((f) => availKinds(f).length).map((f) => ({ fr: href("fr", countrySlug("fr", f.iso2)), en: href("en", countrySlug("en", f.iso2)) })),
  ];
  const urls: string[] = [];
  for (const p of pairs) {
    const alts = `<xhtml:link rel="alternate" hreflang="fr" href="${abs(p.fr)}"/><xhtml:link rel="alternate" hreflang="en" href="${abs(p.en)}"/><xhtml:link rel="alternate" hreflang="x-default" href="${abs(p.fr)}"/>`;
    urls.push(`<url><loc>${abs(p.fr)}</loc>${alts}</url>`, `<url><loc>${abs(p.en)}</loc>${alts}</url>`);
  }
  const fr = await publishedPosts("fr");
  const en = await publishedPosts("en");
  for (const p of [...fr, ...en]) {
    const twin = (p.data.lang === "fr" ? en : fr).find((q) => q.data.translationKey === p.data.translationKey);
    const mod = (p.data.updated || p.data.date).toISOString().slice(0, 10);
    const alts = twin ? `<xhtml:link rel="alternate" hreflang="${p.data.lang}" href="${abs(postHref(p))}"/><xhtml:link rel="alternate" hreflang="${twin.data.lang}" href="${abs(postHref(twin))}"/>` : "";
    urls.push(`<url><loc>${abs(postHref(p))}</loc><lastmod>${mod}</lastmod>${alts}</url>`);
  }
  return xml(`<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">${urls.join("")}</urlset>`);
}
