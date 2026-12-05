import { readFileSync, writeFileSync, mkdirSync, existsSync, statSync } from "node:fs";
import { dirname, join, resolve, isAbsolute } from "node:path";
import { fileURLToPath } from "node:url";

const repoDir = dirname(fileURLToPath(import.meta.url));
const srcPath = join(repoDir, "entry.png");

if (!existsSync(srcPath)) {
  throw new Error("entry.png not found next to main.ts");
}
const st = statSync(srcPath);
if (st.size === 0) {
  throw new Error("entry.png is empty");
}
if (st.size > 1024 * 1024) {
  throw new Error("entry.png exceeds 1 MiB: " + st.size + " bytes");
}
const buf = readFileSync(srcPath);
const PNG_SIG = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
for (let i = 0; i < 8; i++) {
  if (buf[i] !== PNG_SIG[i]) {
    throw new Error("entry.png is not a PNG file");
  }
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width < 1 || width > 1024 || height < 1 || height > 1024) {
  throw new Error("entry.png dimensions out of range: " + width + "x" + height);
}

const outEnv = process.env.MAKEFUN_OUTPUT_DIR;
if (!outEnv) {
  throw new Error("MAKEFUN_OUTPUT_DIR is not set");
}
if (outEnv.length > 4096) {
  throw new Error("MAKEFUN_OUTPUT_DIR path is too long: " + outEnv.length + " characters");
}
const outDir = isAbsolute(outEnv) ? outEnv : resolve(repoDir, outEnv);
mkdirSync(outDir, { recursive: true });
const outPath = join(outDir, "entry.png");
writeFileSync(outPath, buf);
console.log("wrote " + outPath + " (" + buf.length + " bytes, " + width + "x" + height + ")");
