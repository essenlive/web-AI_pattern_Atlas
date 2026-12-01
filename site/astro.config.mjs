import { defineConfig } from "astro/config";

export default defineConfig({
  site: "https://essenlive.github.io",
  base: "/web-AI_pattern_Atlas",
  trailingSlash: "always",
  vite: {
    // les motifs et le classement vivent à la racine du dépôt, hors de site/
    server: { fs: { allow: [".."] } },
  },
});
