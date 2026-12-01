export const DEPOT = "https://github.com/essenlive/web-AI_pattern_Atlas";

/** Construit un lien interne qui respecte le chemin de base de GitHub Pages. */
export function lien(chemin = ""): string {
  const base = import.meta.env.BASE_URL.replace(/\/$/, "");
  const propre = chemin.replace(/^\//, "");
  return `${base}/${propre}${propre && !propre.endsWith("/") && !propre.includes("#") ? "/" : ""}`;
}

export const ORDRE_SIGNAL = { fort: 3, moyen: 2, faible: 1 } as const;

export const LIBELLE_STATUT: Record<string, string> = {
  propose: "proposé, en attente de relecture",
  valide: "validé",
  conteste: "contesté",
  obsolete: "obsolète",
};

export const LIBELLE_NATURE: Record<string, string> = {
  reconstitue: "Exemple reconstitué",
  anonymise: "Exemple anonymisé",
};
