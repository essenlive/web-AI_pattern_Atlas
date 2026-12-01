import { defineCollection, z } from "astro:content";
import { glob } from "astro/loaders";

// Le schéma de référence est schema/motif.schema.json (validé par scripts/valider.py).
// Celui-ci n'en reprend que ce dont le site a besoin pour s'afficher.
const supports = z.enum(["texte", "mail", "web", "visuel", "video", "audio"]);

const motifs = defineCollection({
  loader: glob({
    pattern: "**/*.yaml",
    base: "../motifs",
    generateId: ({ data }) => String(data.id),
  }),
  schema: z.object({
    id: z.string(),
    titre: z.string(),
    supports: z.array(supports),
    categorie: z.string().optional(),
    description: z.string(),
    pourquoi: z.string().optional(),
    signal: z.enum(["faible", "moyen", "fort"]),
    prevalence_humaine: z.string(),
    antidote: z.string(),
    exemples: z.array(
      z.object({
        nature: z.enum(["reconstitue", "anonymise"]),
        contenu: z.string().optional(),
        image: z.string().optional(),
        alt: z.string().optional(),
        annotations: z.array(z.string()).optional(),
        version_humaine: z.string().optional(),
      }),
    ),
    sources: z.array(
      z.object({ titre: z.string(), url: z.string().url(), licence: z.string().optional() }),
    ),
    statut: z.enum(["propose", "valide", "conteste", "obsolete"]),
    observe_depuis: z.string().optional(),
    vote: z.object({ issue: z.number() }).optional(),
    voir_aussi: z.array(z.string()).optional(),
    auteurs: z.array(z.string()),
    cree_le: z.coerce.date(),
    modifie_le: z.coerce.date().optional(),
  }),
});

export const collections = { motifs };
