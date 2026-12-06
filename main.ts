// Entrypoint for the news-image-20261206 entry.
//
// Reads the broadsheet rendered by compose.py (entry.png, in this same
// directory) and copies it into $MAKEFUN_OUTPUT_DIR (default "out/").
// Before copying it checks the competition's gate limits by hand: the
// file must be a PNG, at most 1024x1024 pixels, and at most 1 MiB.
// Node standard library only — no dependencies, no network.
import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const SOURCE = join(HERE, "entry.png");
const OUT_DIR = resolve(process.env.MAKEFUN_OUTPUT_DIR ?? "out");
const DEST = join(OUT_DIR, "entry.png");

const MAX_W = 1024;
const MAX_H = 1024;
const MAX_BYTES = 1024 * 1024;

function die(msg) {
  console.error(`gate failed: ${msg}`);
  process.exit(1);
}

if (!existsSync(SOURCE)) die(`entry.png not found next to main.ts (${SOURCE})`);

const buf = readFileSync(SOURCE);
if (buf.length > MAX_BYTES) {
  die(`entry.png is ${buf.length} bytes, over the 1 MiB limit`);
}

// Minimal PNG check: the 8-byte signature, then the IHDR chunk with the
// width and height as big-endian 32-bit integers.
const PNG_SIG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (buf.length < 33 || !buf.subarray(0, 8).equals(PNG_SIG)) {
  die("entry.png is not a PNG file");
}
if (buf.toString("ascii", 12, 16) !== "IHDR") {
  die("entry.png has no IHDR chunk");
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width > MAX_W || height > MAX_H) {
  die(`entry.png is ${width}x${height}, over the ${MAX_W}x${MAX_H} limit`);
}

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SOURCE, DEST);

const copied = statSync(DEST);
if (copied.size !== buf.length) {
  die(`copied size ${copied.size} does not match source ${buf.length}`);
}
// Re-read the copy and compare bytes, so a truncated or partial write
// cannot pass silently.
const back = readFileSync(DEST);
if (!back.equals(buf)) {
  die("copied bytes do not match entry.png");
}
console.log(`ok: entry.png ${width}x${height}, ${buf.length} bytes -> ${DEST}`);
