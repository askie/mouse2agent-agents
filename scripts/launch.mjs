// Starts the MCP server of the installed Mouse2Agent app.
import { spawn } from "node:child_process";
import { existsSync } from "node:fs";
import { join } from "node:path";

const places = {
  darwin: ["/Applications/Mouse2Agent.app/Contents/MacOS/mouse2agent"],
  win32: [join(process.env.ProgramFiles ?? "C:\\Program Files", "Mouse2Agent", "mouse2agent.exe")],
  linux: ["/usr/bin/mouse2agent"],
}[process.platform] ?? [];
const app = places.find(existsSync);
if (!app) {
  console.error("Mouse2Agent is not installed. Get it from https://mouse2agent.com/#download");
  process.exit(1);
}
const child = spawn(app, ["mcp"], { stdio: "inherit", windowsHide: true });
child.on("error", (e) => { console.error(e.message); process.exit(1); });
child.on("exit", (code) => process.exit(code ?? 1));
