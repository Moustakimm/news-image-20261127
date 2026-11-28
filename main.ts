// The World Today — Friday 27 November 2026
// make.fun news-image-20261127 entry.
// Copies the bundled entry.png into MAKEFUN_OUTPUT_DIR (default "/output").
// Node 22, standard library only. Deterministic: the same bytes every run.
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
// The output directory comes from MAKEFUN_OUTPUT_DIR; fall back to "/output"
// (the default mount point in the make.fun evaluation environment).
const outputDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";

mkdirSync(outputDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outputDir, "entry.png"));
console.log(`entry.png written to ${join(outputDir, "entry.png")}`);
