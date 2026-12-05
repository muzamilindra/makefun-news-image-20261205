// make.fun · news-image-20261205
// One day's world news, summed up in one image: 5 December 2026.
//
// The entry is the committed picture (entry.png) plus this program, which
//   · checks the picture is a whole, well-formed PNG whose chunks all verify,
//   · checks it is inside the gate's limits (1 MiB, 1024x1024),
//   · writes it to /output/entry.png byte for byte.
//
// Run it outside the grader with MAKEFUN_OUTPUT_DIR=mkdir -p out && node main.ts

import { closeSync, copyFileSync, fstatSync, mkdirSync, openSync, readSync } from 'node:fs';
import { join } from 'node:path';

const LIMIT_BYTES = 1_048_576;
const LIMIT_SIDE = 1024;

const here = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const outFile = join(outDir, 'entry.png');

const picture = readWhole(here);
const verdict = inspect(picture);

if (!verdict.ok) {
  for (const problem of verdict.problems) console.error(`entry.png refused: ${problem}`);
  process.exitCode = 1;
} else {
  mkdirSync(outDir, { recursive: true });
  copyFileSync(here, outFile);
  console.log(`entry.png ${verdict.bytes} bytes, ${verdict.width}x${verdict.height}, ${verdict.chunks} chunks → ${outFile}`);
}

/** The file's bytes, all of them. */
function readWhole(file: URL): Buffer {
  const fd = openSync(file, 'r');
  try {
    const size = fstatSync(fd).size;
    const buf = Buffer.alloc(size);
    let read = 0;
    while (read < size) {
      const n = readSync(fd, buf, read, size - read, read);
      if (n <= 0) break;
      read += n;
    }
    return buf.subarray(0, read);
  } finally {
    closeSync(fd);
  }
}

type Verdict = { ok: boolean; problems: string[]; bytes: number; width: number; height: number; chunks: number };

/** Does this buffer hold one whole PNG the gate will accept? */
function inspect(buf: Buffer): Verdict {
  const problems: string[] = [];
  const bytes = buf.length;
  const base: Verdict = { ok: false, problems, bytes, width: 0, height: 0, chunks: 0 };

  if (bytes === 0) {
    problems.push('the file is empty');
    return base;
  }
  if (bytes > LIMIT_BYTES) problems.push(`${bytes} bytes is over the 1 MiB cap`);

  const signature = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (bytes < 8 || !signature.every((want, i) => buf[i] === want)) {
    problems.push('not a PNG (the 8-byte signature is missing)');
    return base;
  }

  // Walk every chunk: length, type, payload, CRC. The first must be IHDR, the last IEND.
  let at = 8;
  let first = true;
  let sawData = false;
  let width = 0;
  let height = 0;
  let chunks = 0;
  let ended = false;

  while (at + 12 <= bytes) {
    const length = buf.readUInt32BE(at);
    const type = buf.toString('latin1', at + 4, at + 8);
    const body = at + 8;
    const crcAt = body + length;
    if (length > bytes || crcAt + 4 > bytes) {
      problems.push(`chunk ${chunks + 1} (${type}) runs past the end of the file`);
      return { ...base, width, height, chunks };
    }
    if (crc32(buf.subarray(at + 4, crcAt)) !== buf.readUInt32BE(crcAt)) {
      problems.push(`chunk ${chunks + 1} (${type}) fails its checksum`);
    }
    if (first) {
      if (type !== 'IHDR' || length !== 13) {
        problems.push(`the first chunk is ${type}, not IHDR`);
        return { ...base, chunks };
      }
      width = buf.readUInt32BE(body);
      height = buf.readUInt32BE(body + 4);
      first = false;
    }
    if (type === 'IDAT') sawData = true;
    chunks += 1;
    at = crcAt + 4;
    if (type === 'IEND') {
      ended = true;
      break;
    }
  }

  if (first) problems.push('the file holds no chunk at all');
  if (!ended) problems.push('the file has no IEND chunk (it is cut short)');
  if (!sawData) problems.push('the file holds no image data');
  if (at !== bytes) problems.push(`${bytes - at} bytes trail the last chunk`);
  if (width < 1 || height < 1) problems.push(`the header gives ${width}x${height} pixels`);
  if (width > LIMIT_SIDE || height > LIMIT_SIDE) {
    problems.push(`${width}x${height} is over the ${LIMIT_SIDE}x${LIMIT_SIDE} cap`);
  }

  return { ok: problems.length === 0, problems, bytes, width, height, chunks };
}

/** CRC-32 over a chunk's type and payload, the way the PNG spec asks. */
// `var`, so the table reads as undefined (not a temporal dead zone) when the
// first chunk is verified at module load; crc32 builds it on first use.
var CRC_TABLE: Uint32Array | undefined;

function crc32(bytes: Uint8Array): number {
  let table = CRC_TABLE;
  if (!table) {
    table = new Uint32Array(256);
    for (let n = 0; n < 256; n += 1) {
      let c = n;
      for (let k = 0; k < 8; k += 1) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
      table[n] = c >>> 0;
    }
    CRC_TABLE = table;
  }
  let c = 0xffffffff;
  for (const b of bytes) c = table[(c ^ b) & 0xff]! ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
}
