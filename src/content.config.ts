import { defineCollection } from 'astro:content';
import { z } from 'astro/zod';
import { file, glob } from 'astro/loaders';

// Every picture needs a credit. In articles, lead: false keeps it in the list only.
const picture = (image: any) => z.object({ src: image(), alt: z.string(), caption: z.string().optional(), credit: z.string(), url: z.string().url().optional(), licence: z.string().optional(), lead: z.boolean().default(true) }).optional();
const level = z.enum(['documented', 'probable', 'hearsay']);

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
    chassis: z.string().optional(), // lists the article under this number in Cars, for a car without a page of its own
    image: picture(image),
    evidence: z.array(z.object({ claim: z.string(), level, why: z.string() })).min(1),
    sources: z.array(z.object({ title: z.string(), url: z.string().url().optional(), note: z.string().optional(), incomplete: z.boolean().default(false) })).min(1),
  }).refine((a) => a.draft || !a.sources.some((s) => s.incomplete), {
    message: 'A published article cannot have an incomplete source. Complete it or keep draft: true.',
  }),
});
// One file per unrestored car, named after the chassis number. The text answers "How original is it?".
const cars = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/cars' }),
  schema: ({ image }) => z.object({
    model: z.string(),
    type: z.string(),
    summary: z.string(),
    order: z.number(),
    draft: z.boolean().default(false),
    story: z.string().optional(), // id of the article about this car
    image: picture(image),
    facts: z.array(z.object({ label: z.string(), value: z.string() })).min(1),
    films: z.array(z.object({ id: z.string(), title: z.string(), caption: z.string() })).default([]), // YouTube ids
    life: z.array(z.object({ when: z.string(), what: z.string(), level })).min(1),
    open: z.array(z.string()).min(1),
    sources: z.array(z.object({ title: z.string(), url: z.string().url().optional(), note: z.string() })).min(1),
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
export const collections = { articles, cars, links };
