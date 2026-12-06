// Entrypoint for the news-image-20261206 entry (v2 build).
//
// The broadsheet is rendered by compose.py into entry.png in this same
// directory. This program gate-checks that image by hand (PNG magic,
// dimensions, byte size) and copies it into $MAKEFUN_OUTPUT_DIR
// (default "out/"), then re-reads the copy and compares every byte, so
// a truncated write cannot pass silently. Node standard library only:
// no dependencies, no network, deterministic output.
import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const IMAGE = join(HERE, "entry.png");
const OUT = resolve(process.env.MAKEFUN_OUTPUT_DIR ?? "out");
const DEST = join(OUT, "entry.png");

const LIMIT_W = 1024;
const LIMIT_H = 1024;
const LIMIT_BYTES = 1024 * 1024;

function fail(msg) {
  console.error(`gate failed: ${msg}`);
  process.exit(1);
}

if (!existsSync(IMAGE)) {
  fail(`entry.png not found next to main.ts (${IMAGE})`);
}

const bytes = readFileSync(IMAGE);
if (bytes.length > LIMIT_BYTES) {
  fail(`entry.png is ${bytes.length} bytes, over the 1 MiB limit`);
}

// Minimal PNG validation: the 8-byte signature, then the IHDR chunk
// holding width and height as big-endian 32-bit integers.
const MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (bytes.length < 33 || !bytes.subarray(0, 8).equals(MAGIC)) {
  fail("entry.png is not a PNG file");
}
if (bytes.toString("ascii", 12, 16) !== "IHDR") {
  fail("entry.png has no IHDR chunk");
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > LIMIT_W || height > LIMIT_H) {
  fail(`entry.png is ${width}x${height}, over the ${LIMIT_W}x${LIMIT_H} limit`);
}

mkdirSync(OUT, { recursive: true });
copyFileSync(IMAGE, DEST);

const copied = statSync(DEST);
if (copied.size !== bytes.length) {
  fail(`copied size ${copied.size} does not match source ${bytes.length}`);
}
const back = readFileSync(DEST);
if (!back.equals(bytes)) {
  fail("copied bytes do not match entry.png");
}
console.log(`ok: entry.png ${width}x${height}, ${bytes.length} bytes -> ${DEST}`);
