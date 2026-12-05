// news-image-20261205: entrypoint for make.fun's "Sum up 5 December's
// world news in one image" bounty.
//
// What this program does: the entry image (entry.png, drawn offline by
// gen_image.py in this same repository) is copied to the grader's output
// directory as entry.png. The copy is byte-for-byte, so two runs of this
// program always produce the same bytes.
//
// The image itself is a one-page newspaper front page, 1024x1024, that
// sums up Saturday 5 December 2026: the Sarov blast, the Kyiv strikes,
// the Gaza floods, Kim's state visit to China, the Senate's Epstein-files
// bill and a record El Niño, plus a ticker of the day's smaller stories.
//
// Run it locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// (MAKEFUN_OUTPUT_DIR stands in for /output outside the grader.)

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const IMAGE = "entry.png";
const MAX_BYTES = 1_048_576;
const MAX_SIDE = 1024;

function fail(message: string): never {
  console.error(`main.ts: ${message}`);
  process.exit(1);
}

function pngSize(head: Buffer): { width: number; height: number } | null {
  const magic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (head.length < 24 || !magic.every((v, i) => head[i] === v)) return null;
  if (head.toString("ascii", 12, 16) !== "IHDR") return null;
  return { width: head.readUInt32BE(16), height: head.readUInt32BE(20) };
}

const here = new URL(".", import.meta.url).pathname;
const source = join(here, IMAGE);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, IMAGE);

let bytes: number;
let size: { width: number; height: number } | null;
try {
  bytes = statSync(source).size;
  size = pngSize(readFileSync(source).subarray(0, 24));
} catch (err) {
  fail(`cannot read ${IMAGE} beside this file (${(err as Error).message})`);
}

if (bytes > MAX_BYTES) {
  fail(`${IMAGE} is ${bytes.toLocaleString("en-US")} bytes, over the ${MAX_BYTES.toLocaleString("en-US")} byte cap`);
}
if (size === null) {
  fail(`${IMAGE} is not a PNG whose size can be read from its header`);
}
if (size.width > MAX_SIDE || size.height > MAX_SIDE) {
  fail(`${IMAGE} is ${size.width}x${size.height} pixels, over the ${MAX_SIDE}x${MAX_SIDE} cap`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
console.log(`main.ts: wrote ${target} (${bytes.toLocaleString("en-US")} bytes, ${size.width}x${size.height} PNG)`);
