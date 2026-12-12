#!/usr/bin/env node
// stage-assets.mjs — copy each frame's named asset_candidates from capture/ into
// assets/ so frame workers reference real project-local files and assembly/preview
// resolves them. Runs after visual design locks before frame building;
// assemble-index.mjs re-runs the same staging idempotently as a backstop.
//
// Reads:  --storyboard STORYBOARD.md, --hyperframes <project root>.
// Writes: assets/<relpath> for each named, found asset.
// Exit 0 when all named assets stage cleanly; exit 1 on missing, ambiguous, or
// conflicting required assets (anomalies).

import { existsSync, readFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { parseStoryboard } from "../../shared-storyboard/scripts/lib/storyboard.mjs";
import { stageAssets } from "../../shared-storyboard/scripts/lib/assets.mjs";

const argv = process.argv.slice(2);
const flag = (name, def) => {
  const i = argv.indexOf(`--${name}`);
  return i >= 0 && i + 1 < argv.length ? argv[i + 1] : def;
};
function die(msg) {
  console.error(`✗ stage-assets.mjs: ${msg}`);
  process.exit(1);
}

const hyperframesDir = resolve(flag("hyperframes", "."));
const storyboardPath = resolve(flag("storyboard", join(hyperframesDir, "STORYBOARD.md")));

if (!existsSync(storyboardPath)) die(`STORYBOARD.md not found at ${storyboardPath}`);
const manifest = parseStoryboard(readFileSync(storyboardPath, "utf8"));

const { staged, wanted, anomalies } = stageAssets({ hyperframesDir, frames: manifest.frames });

console.log(`✓ staged ${staged}/${wanted.size} asset(s) into assets/`);
if (anomalies.length) {
  console.log(`\nrequired asset failures:`);
  for (const a of anomalies) console.log(`  - ${a}`);
  process.exitCode=1;
}
