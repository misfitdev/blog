// Contents-page order. Sections never reorder by recency.
export const sections = [
  {
    slug: "dispatches",
    name: "Dispatches",
    blurb: "Essays and opinions.",
  },
  {
    slug: "liner-notes",
    name: "Liner Notes",
    blurb: "Write-ups on projects from the lineup.",
  },
  {
    slug: "repair-manual",
    name: "Repair Manual",
    blurb: "How-tos and fixes.",
  },
  {
    slug: "prank-calls",
    name: "Prank Calls",
    blurb: "Satire. Do not adopt.",
  },
] as const;

export type Section = (typeof sections)[number];
export type SectionSlug = Section["slug"];

export const sectionSlugs = sections.map((s) => s.slug) as [SectionSlug, ...SectionSlug[]];

export function sectionBySlug(slug: SectionSlug): Section {
  return sections.find((s) => s.slug === slug)!;
}
