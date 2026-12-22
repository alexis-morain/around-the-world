/* Données partagées des pages d'article FR et EN : chemins statiques et JSON-LD. */
import { publishedPosts, postSlug, postHref, translationOf, blogHref, type Post } from "./blog";
import type { Lang } from "./logic";

export async function postPaths(lang: Lang) {
  return (await publishedPosts(lang)).map((post) => ({ params: { slug: postSlug(post) }, props: { post } }));
}

export async function postAlt(post: Post): Promise<{ alt: string; noAlternate: boolean }> {
  const tr = await translationOf(post);
  const other: Lang = post.data.lang === "fr" ? "en" : "fr";
  return tr ? { alt: postHref(tr), noAlternate: false } : { alt: blogHref(other), noAlternate: true };
}

export function postJsonLd(post: Post, site: URL): string {
  const url = new URL(postHref(post), site).href;
  const graph: object[] = [{
    "@type": "BlogPosting",
    headline: post.data.h1 || post.data.title,
    description: post.data.description,
    datePublished: post.data.date.toISOString().slice(0, 10),
    dateModified: (post.data.updated || post.data.date).toISOString().slice(0, 10),
    inLanguage: post.data.lang,
    mainEntityOfPage: url,
    url,
    author: { "@type": "Person", name: "Alexis Morain", url: "https://github.com/alexis-morain" },
    publisher: { "@type": "Organization", name: "Around the World", url: site.href },
  }];
  if (post.data.faq?.length) {
    graph.push({
      "@type": "FAQPage",
      mainEntity: post.data.faq.map((f) => ({ "@type": "Question", name: f.q, acceptedAnswer: { "@type": "Answer", text: f.a } })),
    });
  }
  return JSON.stringify({ "@context": "https://schema.org", "@graph": graph }).replace(/</g, "\\u003c");
}
