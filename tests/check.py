"""Usage: python3 tests/check.py [--app] COMMAND...
Checks the tool list and that control is refused without the app. Pass --app when the app is running."""
import json, subprocess, sys

TOOLS = {"list_computers", "screenshot", "click", "move_mouse", "drag", "scroll", "type_text", "press_keys",
         "read_clipboard", "write_clipboard", "send_files", "list_transfers"}
cmd = sys.argv[1:]
app = cmd[0] == "--app"
p = subprocess.Popen(cmd[app:], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)


def call(i, method, params):
    p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": i, "method": method, "params": params}) + "\n")
    p.stdin.flush()
    return json.loads(p.stdout.readline())["result"]


info = call(1, "initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "check", "version": "1"}})
tools = {t["name"] for t in call(2, "tools/list", {})["tools"]}
assert tools == TOOLS, tools ^ TOOLS
assert call(3, "tools/call", {"name": "list_computers", "arguments": {}}).get("isError", False) != app
p.kill()
print("ok", info["serverInfo"], len(tools), "tools")
