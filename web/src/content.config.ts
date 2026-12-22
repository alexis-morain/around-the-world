// Le contrat de contenu du blog (README, « Le blog »). Les articles sont écrits contre ce
// schéma : un champ qui manque ou une date illisible fait échouer le build, pas la page.
import { defineCollection } from "astro:content";
import { z } from "astro/zod";
import { glob } from "astro/loaders";

const blog = defineCollection({
  loader: glob({ pattern: "**/*.md", base: "./src/content/blog" }),
  schema: z.object({
    /** Balise <title>, 50 à 60 caractères. */
    title: z.string(),
    /** Le H1 de la page s'il diffère du title. */
    h1: z.string().optional(),
    /** Meta description, 140 à 158 caractères. */
    description: z.string(),
    /** Jour de publication : l'article sort au premier build fait ce jour-là ou après (UTC). */
    date: z.coerce.date(),
    updated: z.coerce.date().optional(),
    lang: z.enum(["fr", "en"]),
    /** Identique sur les deux versions d'un même article : relie les hreflang. */
    translationKey: z.string(),
    /** Mot-clé principal. Ne s'affiche pas. */
    keyword: z.string(),
    /** Pays du site dont l'article parle (ISO2) : leurs fiches s'affichent en fin d'article. */
    countries: z.array(z.string().length(2)).default([]),
    faq: z.array(z.object({ q: z.string(), a: z.string() })).optional(),
    draft: z.boolean().default(false),
  }),
});

export const collections = { blog };
