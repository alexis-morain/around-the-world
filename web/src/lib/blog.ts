/* Les articles du blog vus du build : seulement ceux qui sont sortis (lib/publication.ts). */
import { getCollection, type CollectionEntry } from "astro:content";
import { isPublished, slugOf } from "./publication";
import { href } from "./i18n";
import type { Lang } from "./logic";

export type Post = CollectionEntry<"blog">;

const ALL = import.meta.env.BLOG_ALL === "1" || process.env.BLOG_ALL === "1";

export async function publishedPosts(lang?: Lang): Promise<Post[]> {
  const all = await getCollection("blog", (p) => isPublished(p.data, new Date(), ALL) && (!lang || p.data.lang === lang));
  return all.sort((a, b) => b.data.date.getTime() - a.data.date.getTime());
}

export const postSlug = (p: Post) => slugOf(p.id);
export const blogHref = (lang: Lang, slug = "") => href(lang, `blog/${slug ? slug + "/" : ""}`);
export const postHref = (p: Post) => blogHref(p.data.lang, postSlug(p));

/** La version de l'article dans l'autre langue, si elle est sortie. */
export async function translationOf(p: Post): Promise<Post | undefined> {
  const other: Lang = p.data.lang === "fr" ? "en" : "fr";
  return (await publishedPosts(other)).find((q) => q.data.translationKey === p.data.translationKey);
}

export function fmtDate(d: Date, lang: Lang): string {
  return new Intl.DateTimeFormat(lang === "fr" ? "fr-FR" : "en-GB", { dateStyle: "long", timeZone: "UTC" }).format(d);
}

/** Temps de lecture, 220 mots par minute. */
export const readingTime = (body = "") => Math.max(1, Math.round(body.split(/\s+/).filter(Boolean).length / 220));
