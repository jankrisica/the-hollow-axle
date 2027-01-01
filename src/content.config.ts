import { defineCollection } from 'astro:content';
import { z } from 'astro/zod';
import { file, glob } from 'astro/loaders';

const articles = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/articles' }),
  schema: ({ image }) => z.object({
    title: z.string(),
    summary: z.string(),
    section: z.enum(['Types', 'Workshop', 'Cars', 'Races']),
    types: z.array(z.string()).min(1),
    updated: z.coerce.date(),
    order: z.number(),
    draft: z.boolean().default(false),
    // Picture for the list and, unless lead is false, for the top of the article. Every picture needs a credit.
    image: z.object({ src: image(), alt: z.string(), caption: z.string().optional(), credit: z.string(), url: z.string().url().optional(), licence: z.string().optional(), lead: z.boolean().default(true) }).optional(),
    evidence: z.array(z.object({ claim: z.string(), level: z.enum(['documented', 'probable', 'hearsay']), why: z.string() })).min(1),
    sources: z.array(z.object({ title: z.string(), url: z.string().url().optional(), note: z.string().optional(), incomplete: z.boolean().default(false) })).min(1),
  }).refine((a) => a.draft || !a.sources.some((s) => s.incomplete), {
    message: 'A published article cannot have an incomplete source. Complete it or keep draft: true.',
  }),
});
const links = defineCollection({
  loader: file('src/data/links.yaml'),
  schema: z.object({
    group: z.enum(['Restorers', 'Parts and engines', 'Collections', 'To watch', 'Builds worth following']),
    name: z.string(), url: z.string().url(),
    text: z.string().min(20), // every link says what it is about
    place: z.string().optional(),
  }),
});
export const collections = { articles, links };
