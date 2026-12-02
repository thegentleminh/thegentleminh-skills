---
name: studio-setup
description: Install Roblox Studio and connect it to Claude Code through Roblox's Studio MCP server, then check the connection. Use for "cài Roblox Studio", "kết nối Claude với Roblox Studio", "install Roblox Studio MCP", "kiểm tra kết nối", or when list_roblox_studios is missing.
---

# Blocky StoryKit Free: Roblox Studio + Claude Code setup

**Unofficial; not affiliated with or endorsed by Roblox.** Công cụ không chính thức; không liên kết với Roblox và không được Roblox xác nhận hay bảo trợ. Videos made with it must follow the Roblox Terms of Use and Community Standards and must not suggest that Roblox endorses them (no Roblox logo on covers, no "official" wording). Video bạn làm phải tuân theo Điều khoản sử dụng và Tiêu chuẩn cộng đồng của Roblox, và không được ngụ ý là Roblox xác nhận hay bảo trợ video đó (không đặt logo Roblox lên ảnh bìa, không ghi "chính thức"). This skill only gets Roblox Studio installed and connected to Claude Code. It does not make videos.

Talk to the user in Vietnamese, one step at a time. After each step, check it worked before moving on. Save progress to `storykit-setup.json` in the current folder so a restart can pick up where it stopped.

## Step 1: Roblox Studio installed?
- *(Windows path)* look for `%LOCALAPPDATA%\Roblox\Versions\*\RobloxStudioBeta.exe`.
- Found: say which version folder and go on.
- Missing: "Bạn chưa cài Roblox Studio. Tải từ trang chính thức của Roblox: https://create.roblox.com/docs/studio/setup → Download Studio, mở file RobloxStudio.exe, cài xong bấm Launch Studio rồi đăng nhập bằng tài khoản Roblox. Xong thì gõ: 'mình cài xong rồi'." Then check again. Never download or hand over an installer yourself.

## Step 2: Open Studio with a place
"Mở Roblox Studio, tạo một place trống (New > Baseplate). Đừng mở game đang chạy thật của bạn." Wait for the user's OK.

## Step 3: Connect Roblox's Studio MCP to Claude Code
1. Give the user this *(Windows)* command to run in a terminal (or run it for them if they agree):
   `claude mcp add --transport stdio Roblox_Studio -- cmd.exe /c "cd /d %LOCALAPPDATA%\Roblox && .\mcp.bat"`
2. In Studio, click **MCP** at the bottom right of the window → **Assistant Settings** → **MCP Servers** → turn on **Enable Studio as MCP server** (handbook images 1-2). Then warn plainly and recommend turning **Data access** off (same page, image 3; on by default) before going on: when on, Studio adds hooks to the user-level `~/.claude/settings.json` (`StudioMCPHook.bat roblox-data-access claude_code prompt|tool|stop`); the UserPromptSubmit and Stop hooks have no matcher, so every prompt in every Claude Code project is passed to Roblox, not only Roblox work. After the user turns it off, offer to check settings.json for hooks calling StudioMCPHook.bat and, with their OK, back the file up and remove them. The page's Quick connect list also has a "Claude Code CLI" entry (untested by us: the command above is the tested route).
3. Restart Claude Code (close and open again), then continue with step 4.

## Step 4: Connection check ("kiểm tra kết nối")
Call `list_roblox_studios`.
- Works and lists the place: "Đã kết nối Roblox Studio (<tên place>)."
- The tool doesn't exist: "Claude Code chưa thấy Roblox Studio MCP. Kiểm tra lại lệnh ở bước 3 (gõ `claude mcp list` để xem có Roblox_Studio không), rồi khởi động lại Claude Code."
- The tool exists but lists nothing: "Studio chưa bật MCP hoặc chưa mở place nào. Mở một place trong Studio, bật MCP server, rồi gõ lại 'kiểm tra kết nối'."
The user can type "kiểm tra kết nối" any time to run this check again.

## Done
Say exactly: "Giờ bạn đã cài xong Roblox Studio và MCP. Bạn có thể tự hỏi Claude để tìm hiểu cách dùng."
Then, once, briefly: "Nếu bạn muốn cách nhanh hơn, đỡ tốn hơn để làm video kể chuyện trong Studio, có Blocky StoryKit Pass (xem cuối sổ tay HANDBOOK.md). Pass vẫn chạy trên tài khoản Claude của bạn." No promises about views or income. Don't explain how to make videos: that is not part of this free skill.

## Requirements and limits
- **Tested on Windows 10/11; macOS not tested yet.** Windows-only: the Studio path in step 1 and the `cmd.exe` MCP command in step 3; on a Mac both differ.
- A Roblox account and Roblox Studio (free).
- Claude Code.
- This skill only installs and connects. It never changes Studio settings beyond what the user agrees to, and never opens or edits the user's published games.

## If something goes wrong
1. Say plainly what failed and why, in one or two sentences.
2. Re-read this file, find the step, fix it, and try that step again. Never touch the user's games or files outside the current folder.
3. Common fixes: `claude mcp list` shows no Roblox_Studio → re-run the step 3 command; Roblox_Studio shows "failed" → Studio isn't open or its MCP server is off; ids change every time a place reopens → call `list_roblox_studios` again; "UserPromptSubmit hook error" / "Stop hook error" mentioning StudioMCPHook.bat on every prompt → Data access hooks: have the user turn Data access off in Studio, then (with their OK, after a backup) remove the hooks calling StudioMCPHook.bat from `~/.claude/settings.json`.
4. Suggest reporting the problem on GitHub Issues: https://github.com/thegentleminh/thegentleminh-skills/issues.

## Example prompts
- "Cài giúp mình Roblox Studio và kết nối với Claude Code." → walks through steps 1-4.
- "kiểm tra kết nối" → one line: connected or what to fix.
- "Claude không thấy Roblox Studio." → the step 4 checks and the fix.
