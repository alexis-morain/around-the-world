export const GET = () => new Response("User-agent: *\nAllow: /\n\nSitemap: https://aroundtheworld.morain.fr/sitemap.xml\n", { headers: { "Content-Type": "text/plain; charset=utf-8" } });
