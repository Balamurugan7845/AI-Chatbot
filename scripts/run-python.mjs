import { spawn } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const rootDir = path.resolve(__dirname, "..");

function resolvePython() {
  const candidates = [
    path.join(rootDir, ".venv", "Scripts", "python.exe"),
    path.join(rootDir, ".venv", "bin", "python"),
    path.join(rootDir, "apps", "api", "venv", "Scripts", "python.exe"),
    path.join(rootDir, "apps", "api", "venv", "bin", "python"),
  ];

  for (const candidate of candidates) {
    if (fs.existsSync(candidate)) {
      return candidate;
    }
  }
  return process.platform === "win32" ? "python" : "python3";
}

const args = process.argv.slice(2);
if (args.length === 0) {
  console.error("Usage: node scripts/run-python.mjs <module-or-args...>");
  process.exit(1);
}

const pythonExe = resolvePython();
const child = spawn(pythonExe, args, {
  stdio: "inherit",
  env: { ...process.env },
});

child.on("exit", (code) => {
  process.exit(code ?? 1);
});
