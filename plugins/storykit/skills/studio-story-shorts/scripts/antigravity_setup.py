"""Blocky StoryKit for Google Antigravity (trial): install this skill as an Antigravity plugin.

    python antigravity_setup.py            # install or update (keeps a Pass code you already pasted)
    python antigravity_setup.py --open     # same, then open mcp_config.json in Notepad to paste the code (Windows)
    python antigravity_setup.py --remove   # remove the plugin from Antigravity

What it writes (nothing else on your computer is touched):
    ~/.gemini/config/plugins/storykit/plugin.json        name, version, description
    ~/.gemini/config/plugins/storykit/skills/...         a copy of this skill (SKILL.md, scripts, examples)
    ~/.gemini/config/plugins/storykit/mcp_config.json    the Blocky StoryKit Pass server + Roblox Studio's MCP server

Your Pass code goes into mcp_config.json by YOU: replace PASTE_YOUR_PASS_CODE_HERE (keep the quotes) and save, then
restart Antigravity. Antigravity keeps it in that plain text file (Claude Code keeps it in the system's secure
store), so don't share or sync that folder. This script never reads, prints or sends the code.
The install id header is the same one-computer id Claude Code sends (storykit_sync.py install-header).
Standard library only. Tested on Windows 10 with Antigravity 2.36 (2026-11-29).
"""
import argparse, json, os, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent            # .../skills/studio-story-shorts/scripts
SKILL = HERE.parent                               # .../skills/studio-story-shorts
PLUGIN_SRC = SKILL.parent.parent                  # .../plugins/storykit
DEST = Path.home() / ".gemini" / "config" / "plugins" / "storykit"
PLACEHOLDER = "PASTE_YOUR_PASS_CODE_HERE"
SERVER = "https://thegentleminh.com/mcp/"


def install_header():
    r = subprocess.run([sys.executable, "-I", str(HERE / "storykit_sync.py"), "install-header"], capture_output=True, text=True)
    try:
        return json.loads(r.stdout)
    except Exception:
        sys.exit("Couldn't make the install id (storykit_sync.py install-header failed). Check Python, then run again.")


def studio_entry():
    if os.name == "nt":
        return {"command": "cmd.exe", "args": ["/c", "cd /d %LOCALAPPDATA%\\Roblox && .\\mcp.bat"]}
    return None   # macOS/Linux: not tested; add Studio's MCP entry from Studio's own instructions


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--open", action="store_true", help="open mcp_config.json in Notepad afterwards (Windows)")
    ap.add_argument("--remove", action="store_true", help="remove the plugin from Antigravity")
    a = ap.parse_args()

    if a.remove:
        if DEST.exists():
            shutil.rmtree(DEST)
        print("Đã gỡ Blocky StoryKit khỏi Antigravity (thư mục", DEST, "). Khởi động lại Antigravity.")
        return

    # keep a Pass code the user already pasted (re-running the script updates the skill, not the code)
    old_auth = None
    cfg = DEST / "mcp_config.json"
    if cfg.exists():
        try:
            old_auth = json.loads(cfg.read_text(encoding="utf-8"))["mcpServers"]["storykit-pass"]["headers"]["Authorization"]
        except Exception:
            old_auth = None
    if old_auth and PLACEHOLDER in old_auth:
        old_auth = None

    DEST.mkdir(parents=True, exist_ok=True)
    skills = DEST / "skills" / SKILL.name
    if skills.exists():
        shutil.rmtree(skills)
    shutil.copytree(SKILL, skills, ignore=shutil.ignore_patterns("__pycache__"))
    pj = json.loads((PLUGIN_SRC / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    (DEST / "plugin.json").write_text(json.dumps({"name": "storykit", "version": pj.get("version"), "description": pj.get("description")},
                                                 ensure_ascii=False, indent=2), encoding="utf-8")
    servers = {"storykit-pass": {"serverUrl": SERVER,
                                 "headers": {"Authorization": old_auth or f"Bearer {PLACEHOLDER}", **install_header()}}}
    st = studio_entry()
    if st:
        servers["Roblox_Studio"] = st
    cfg.write_text(json.dumps({"mcpServers": servers}, indent=2), encoding="utf-8")

    print("Đã cài Blocky StoryKit vào Antigravity:", DEST)
    if old_auth:
        print("- Mã Pass bạn dán trước đây vẫn được giữ.")
    else:
        print(f"- Mở {cfg} , thay chữ {PLACEHOLDER} bằng Mã Pass của bạn (giữ dấu ngoặc kép), lưu lại.")
        print("  Mã Pass nằm trong file thường này (không như Claude Code cất trong kho bảo mật): đừng chia sẻ hay đồng bộ thư mục đó.")
    if not st:
        print("- Máy không phải Windows: tự thêm MCP server của Roblox Studio vào file trên theo hướng dẫn của Studio (chưa thử).")
    print("- Khởi động lại Antigravity.")
    print("- Mở Roblox Studio và place của bạn TRƯỚC, bằng tay (đừng để Antigravity mở Studio: nó mở trên màn hình ẩn, quay chỉ được 15 fps).")
    print("- Antigravity hỏi duyệt từng lệnh và từng công cụ. Muốn chạy trọn video không phải bấm liên tục thì cho phép các công cụ")
    print("  của storykit-pass và Roblox_Studio cùng các lệnh python/ffmpeg; cho phép tự chạy mọi lệnh là đánh đổi an toàn, bạn tự quyết.")
    if a.open and os.name == "nt":
        subprocess.Popen(["notepad.exe", str(cfg)])


if __name__ == "__main__":
    main()
