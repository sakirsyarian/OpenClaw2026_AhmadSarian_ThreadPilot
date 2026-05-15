# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## What Goes Here

Things like:

- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

Add whatever helps you do your job. This is your cheat sheet.

## Repliz / Threads

- Repliz credentials are stored in `~/.openclaw/.env` as `REPLIZ_ACCESS_KEY` and `REPLIZ_SECRET_KEY`.
- Connected Threads account currently used for Marlina Nia: `@marlinania56`.
- Primary purpose of weekly Threads history: prevent duplicate or overly similar content within the same Monday–Sunday content week.
- Before creating/scheduling new Threads content, check the current weekly history file and avoid repeating similar `theme`, `angle`, `hook`, or keyword cluster.
- Threads character limit: each single post and each nested reply/post segment must be max 500 characters. For thread/nested content, split into multiple segments where every `description` is <= 500 characters.
- After a Threads post is successfully created or scheduled via Repliz, append compact metadata to weekly history using Monday–Sunday WIB weeks:
  - Directory: `memory/threads-history/`
  - File format: `YYYY-MM-DD_to_YYYY-MM-DD.json`
  - Helper: `scripts/threads_history.py`
- Metadata fields to keep: `timestamp`, `theme`, `angle`, `hook`, `keywords`, `scheduleId`, and `postId` when available.
- Do **not** store full captions, full API responses, tokens, credentials, or sensitive data in history files.
- After updating history, report back with: Tema, Schedule ID, Status, and File memory.

## Related

- [Agent workspace](/concepts/agent-workspace)
