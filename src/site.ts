import { getCollection } from 'astro:content';

export const SITE = {
  name: 'The Hollow Axle',
  descriptor: 'Prewar Bugatti, Type 35 onwards',
  tagline: 'Everyone knows the radiator. This site is about the rest.',
  description: 'How the prewar Grand Prix Bugattis were built, painted, raced and told apart, with sources and a plain note on how sure each claim is.',
};
export const LEVELS = { documented: 'Documented', probable: 'Probable', hearsay: 'Hearsay' } as const;

// Drafts show in `npm run dev` and in preview builds (SHOW_DRAFTS=1), never in production.
const showDrafts = import.meta.env.DEV || process.env.SHOW_DRAFTS === '1';

export async function getArticles() {
  const all = await getCollection('articles', ({ data }) => showDrafts || !data.draft);
  return all.sort((a, b) => a.data.order - b.data.order);
}
export async function getCars() {
  const all = await getCollection('cars', ({ data }) => showDrafts || !data.draft);
  return all.sort((a, b) => a.data.order - b.data.order);
}
export async function getTypes() {
  const seen = new Set([...(await getArticles()).flatMap((a) => a.data.types), ...(await getCars()).map((c) => c.data.type)]);
  return [...seen].sort((a, b) => Number(a) - Number(b));
}
