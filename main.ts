// news-image-20261206 entry program (Node 22, standard library only).
//
// The front page is drawn at build time by tools/draw.py and stored as
// entry.png beside this file. This program only copies those exact bytes
// into the grader's output directory, after checking the PNG really fits
// the competition gate: at most 1024x1024 pixels, at most 1,048,576 bytes.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const GATE_BYTES = 1_048_576;
const GATE_SIDE = 1024;
const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

function fail(message) {
  throw new Error(`entry.png rejected: ${message}`);
}

// Read the PNG bytes and confirm they are a PNG inside the gate.
function loadEntry() {
  const here = dirname(fileURLToPath(import.meta.url));
  const bytes = readFileSync(join(here, 'entry.png'));

  if (bytes.length > GATE_BYTES) {
    fail(`${bytes.length} bytes exceeds the ${GATE_BYTES} byte limit`);
  }
  if (bytes.length < 33 || !bytes.subarray(0, 8).equals(PNG_SIGNATURE)) {
    fail('missing PNG signature');
  }
  // The first chunk must be IHDR: a 13-byte chunk whose width and height
  // are big-endian u32 values at offsets 16 and 20.
  if (bytes.readUInt32BE(8) !== 13) {
    fail('IHDR chunk has the wrong length');
  }
  if (bytes.toString('ascii', 12, 16) !== 'IHDR') {
    fail('first chunk is not IHDR');
  }
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width < 1 || height < 1 || width > GATE_SIDE || height > GATE_SIDE) {
    fail(`dimensions ${width}x${height} exceed the ${GATE_SIDE}x${GATE_SIDE} limit`);
  }
  // A well-formed PNG ends with the 12-byte IEND chunk (zero length,
  // the letters IEND, and its CRC). A truncated file fails here.
  if (
    bytes.length < 45 ||
    bytes.readUInt32BE(bytes.length - 12) !== 0 ||
    bytes.toString('ascii', bytes.length - 8, bytes.length - 4) !== 'IEND'
  ) {
    fail('missing IEND trailer — the PNG looks truncated');
  }
  return { bytes, width, height };
}

function main() {
  const { bytes, width, height } = loadEntry();

  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
  const dest = join(outDir, 'entry.png');

  // Only create the folder and write the file; never touch the folder's
  // permissions or owner.
  mkdirSync(outDir, { recursive: true });
  writeFileSync(dest, bytes);

  // Read the written file back and confirm it is byte-identical, so a
  // partial write is caught here instead of silently passing.
  const written = readFileSync(dest);
  if (!written.equals(bytes)) {
    fail(`wrote ${dest} but the bytes do not match entry.png`);
  }

  const digest = createHash('sha256').update(bytes).digest('hex');
  console.log(
    `wrote ${dest} (${bytes.length} bytes, ${width}x${height}, sha256 ${digest})`,
  );
}

main();
