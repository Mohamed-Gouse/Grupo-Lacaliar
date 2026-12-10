import { resolve } from "node:path";
import { fileURLToPath } from "node:url";
import tailwindcss from "@tailwindcss/vite";
import { defineConfig } from "vite";

const root = fileURLToPath(new URL(".", import.meta.url));

export default defineConfig({
  plugins: [tailwindcss()],
  build: {
    outDir: resolve(root, "static/dist"),
    emptyOutDir: true,
    assetsDir: "",
    rollupOptions: {
      input: resolve(root, "assets/src/main.js"),
      output: {
        entryFileNames: "main.js",
        assetFileNames: "styles.css",
      },
    },
  },
});
