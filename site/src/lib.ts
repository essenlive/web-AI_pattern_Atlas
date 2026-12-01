export const DEPOT = "https://github.com/essenlive/web-AI_pattern_Atlas";

/** Construit un lien interne qui respecte le chemin de base de GitHub Pages. */
export function lien(chemin = ""): string {
  const base = import.meta.env.BASE_URL.replace(/\/$/, "");
  const propre = chemin.replace(/^\//, "");
  return `${base}/${propre}${propre && !propre.endsWith("/") && !propre.includes("#") ? "/" : ""}`;
}

/** Fichier servi depuis public/ (images, favicon). */
export function fichier(chemin: string): string {
  return `${import.meta.env.BASE_URL.replace(/\/$/, "")}/${chemin.replace(/^\//, "")}`;
}

export type Niveau = "faible" | "moyen" | "fort";
export const NIVEAUX: Niveau[] = ["faible", "moyen", "fort"];
export const ORDRE_SIGNAL: Record<Niveau, number> = { faible: 1, moyen: 2, fort: 3 };

// Textes d'interface regroupés ici pour préparer la version anglaise.
export const T = {
  lang: "fr",
  nom: "Atlas des motifs IA",
  signal: "Signal",
  signalAide: "Force du motif comme indice d'IA générative",
  niveaux: {
    faible: "Très répandu aussi chez les humains",
    moyen: "Plus fréquent avec l'IA, sans être rare chez les humains",
    fort: "Quasi absent des productions humaines",
  } as Record<Niveau, string>,
  statut: {
    propose: "Proposé, en attente de relecture",
    valide: "Validé",
    conteste: "Contesté",
    obsolete: "Obsolète",
  } as Record<string, string>,
  nature: {
    reconstitue: "Exemple reconstitué pour l'atlas",
    anonymise: "Exemple anonymisé",
  } as Record<string, string>,
};
