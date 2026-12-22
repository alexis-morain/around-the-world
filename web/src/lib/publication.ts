/*
  La publication différée du blog. Un article daté dans le futur est écrit mais invisible :
  il sort au premier build fait ce jour-là (UTC) ou après. Le workflow « publier » reconstruit
  le site chaque mardi, c'est lui qui fait sortir l'article de la semaine.
  BLOG_ALL=1 au build montre tout (relecture locale), jamais en production.
*/
export const dayOf = (d: Date) => d.toISOString().slice(0, 10);

export function isPublished(post: { date: Date; draft?: boolean }, now: Date = new Date(), all = false): boolean {
  if (post.draft) return false;
  return all || dayOf(post.date) <= dayOf(now);
}

/** Le slug d'un article : le nom du fichier, sans le dossier de langue. */
export const slugOf = (id: string) => id.split("/").pop()!.replace(/\.md$/, "");
