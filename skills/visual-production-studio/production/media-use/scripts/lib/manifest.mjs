import { readFileSync, appendFileSync, mkdirSync, existsSync, realpathSync } from "node:fs";
import { join, resolve, relative, sep } from "node:path";
import { inside, hashFile } from "../../../shared-storyboard/scripts/lib/safety.mjs";

const MANIFEST_FILE = "manifest.jsonl";
const INDEX_FILE = "index.md";

const TYPE_DIRS = {
  bgm: "audio/bgm",
  sfx: "audio/sfx",
  voice: "audio/voice",
  image: "images",
  icon: "images",
  brand: "images",
  video: "video",
};

export function mediaDir(projectDir) {
  return join(projectDir, ".media");
}

export function manifestPath(projectDir) {
  return join(mediaDir(projectDir), MANIFEST_FILE);
}

export function indexPath(projectDir) {
  return join(mediaDir(projectDir), INDEX_FILE);
}

export function typeSubdir(type) {
  const sub = TYPE_DIRS[type];
  if (!sub) throw new Error(`unknown media type: ${type}`);
  return sub;
}

export function typeDirPath(projectDir, type) {
  return join(mediaDir(projectDir), typeSubdir(type));
}

export function readManifest(projectDir) {
  const p = manifestPath(projectDir);
  if (!existsSync(p)) return [];
  const raw = readFileSync(p, "utf8");
  const records = [];
  for (const line of raw.split(/\r?\n/)) {
    const trimmed = line.trim();
    if (!trimmed) continue;
    try {
      records.push(JSON.parse(trimmed));
    } catch {
      // ponytail: skip malformed lines, don't crash
    }
  }
  return records;
}

export function appendRecord(projectDir, record) {
  const dir = mediaDir(projectDir);
  mkdirSync(dir, { recursive: true });
  const typeDir = typeDirPath(projectDir, record.type);
  mkdirSync(typeDir, { recursive: true });

  const p = manifestPath(projectDir);
  const line = JSON.stringify(record) + "\n";
  appendFileSync(p, line);
}

export function findByPrompt(projectDir, prompt, type) {
  const records = readManifest(projectDir);
  return (
    [...records].reverse().find((r) => r.provenance?.prompt === prompt && (type == null || r.type === type)) ||
    null
  );
}

export function findByEntity(projectDir, entity) {
  const lower = entity.toLowerCase();
  const records = readManifest(projectDir);
  return [...records].reverse().find((r) => r.entity && r.entity.toLowerCase() === lower) || null;
}

export function resolveProjectFile(projectDir, rawPath) {
  if (typeof rawPath !== "string" || !rawPath.trim()) return null;
  const cleaned = rawPath.replace(/\\/g, "/");
  const bases = [resolve(projectDir)];
  if (existsSync(bases[0])) {
    try {
      const real = realpathSync(bases[0]);
      if (real !== bases[0]) bases.push(real);
    } catch {
      // ignore realpath errors
    }
  }
  for (const base of bases) {
    try {
      const fullPath = inside(base, cleaned);
      const normalizedPath = relative(base, fullPath).split(sep).join("/");
      return { fullPath, normalizedPath };
    } catch {
      // try next base
    }
  }
  return null;
}

export function isLiveManifestRecord(projectDir, record) {
  if (!record?.path) return null;
  const resolved = resolveProjectFile(projectDir, record.path);
  if (!resolved || !existsSync(resolved.fullPath)) return null;
  let liveSha;
  try {
    liveSha = hashFile(resolved.fullPath);
  } catch {
    return null;
  }
  const recordedSha = record.sha256 || record.sha || null;
  if (recordedSha && recordedSha !== liveSha) return null;
  return { ...resolved, liveSha };
}

export function findRegisteredAsset(
  projectDir,
  { path: targetPath = null, sha256: targetSha = null, type = null } = {},
) {
  let targetNorm = null;
  let resolvedSha = targetSha || null;
  if (targetPath) {
    const target = resolveProjectFile(projectDir, targetPath);
    if (target) {
      targetNorm = target.normalizedPath;
      if (!resolvedSha && existsSync(target.fullPath)) {
        try {
          resolvedSha = hashFile(target.fullPath);
        } catch {
          resolvedSha = null;
        }
      }
    }
  }
  if (!targetNorm && !resolvedSha) return null;

  const records = readManifest(projectDir);
  const liveHashCache = new Map();
  for (const record of [...records].reverse()) {
    if (type != null && record.type !== type) continue;
    const resolved = resolveProjectFile(projectDir, record.path);
    if (!resolved || !existsSync(resolved.fullPath)) continue;

    let liveSha = liveHashCache.get(resolved.fullPath);
    if (liveSha === undefined) {
      try {
        liveSha = hashFile(resolved.fullPath);
      } catch {
        liveSha = null;
      }
      liveHashCache.set(resolved.fullPath, liveSha);
    }
    if (!liveSha) continue;

    const recordedSha = record.sha256 || record.sha || null;
    if (recordedSha && recordedSha !== liveSha) continue;

    if (targetNorm && resolved.normalizedPath === targetNorm) return record;
    if (resolvedSha && liveSha === resolvedSha) return record;
  }
  return null;
}

export function nextId(projectDir, type) {
  const records = readManifest(projectDir);
  const prefix = type;
  let max = 0;
  for (const r of records) {
    if (r.type !== type) continue;
    const m = r.id?.match(new RegExp(`^${prefix}_(\\d+)$`));
    if (m) max = Math.max(max, parseInt(m[1], 10));
  }
  return `${prefix}_${String(max + 1).padStart(3, "0")}`;
}
