# ThreadPilot

**AI social media agent for non-repetitive Threads content.**

ThreadPilot is an AI-powered social media agent that helps creators generate, schedule, and manage Threads content through Repliz while avoiding duplicate or overly similar ideas within the same content week.

The project was built for a hackathon as a working agentic workflow using Codex with GPT-5.5, OpenClaw, Repliz API, weekly JSON memory, and a Python helper script.

---

## Why ThreadPilot?

AI can generate social media captions quickly.

But speed is not the real problem.

The real problem is repetition.

After a while, AI-generated content often starts repeating the same:

- themes
- hooks
- angles
- keywords
- content structure
- brand voice patterns

ThreadPilot solves this by giving the agent a lightweight weekly memory. Before creating or scheduling a new Threads post, the agent checks what has already been posted in the current Monday–Sunday week and avoids content that is duplicate or too similar.

---

## Key Features

- **Persona-aware content generation**  
  Uses a defined brand/persona file to keep tone, style, and content pillars consistent.

- **Threads scheduling via Repliz**  
  Creates and schedules Threads posts through the Repliz API.

- **Weekly content memory**  
  Stores compact metadata in Monday–Sunday JSON files to prevent repeated ideas.

- **Duplicate-content prevention**  
  Checks previous `theme`, `angle`, `hook`, and `keywords` before creating new posts.

- **Threads character-limit validation**  
  Respects Threads' 500-character limit for single posts and nested thread segments.

- **Clear post-action reporting**  
  After scheduling, the agent reports the theme, schedule ID, status, and updated memory file.

- **Safe metadata storage**  
  Stores only compact metadata, not full captions, raw API responses, tokens, or credentials.

---

## Demo Persona

The demo uses a fictional Indonesian career mentor persona named **Marlina Nia**.

Marlina Nia writes about:

- careers
- CV reviews
- interview advice
- salary negotiation
- HR/recruiter POV
- workplace reality
- toxic workplace red flags
- career mindset

Tone:

- casual
- honest
- direct
- slightly sarcastic
- relatable
- Indonesian language
- `lo–gue` style

The persona is defined in:

```txt
SOUL.md
IDENTITY.md
```

---

## How It Works

1. User asks the agent to create or schedule a Threads post.
2. Agent checks the current weekly history file.
3. Agent compares the new content idea against previous themes, angles, hooks, and keywords.
4. If the idea is too similar, the agent changes the angle before posting.
5. Agent writes the content according to the persona.
6. Agent validates the 500-character Threads limit.
7. Agent schedules the post through the Repliz API.
8. Agent stores compact metadata in weekly JSON memory.
9. Agent sends a short report back to the user.

---

## Weekly History Format

ThreadPilot stores weekly history in:

```txt
memory/threads-history/YYYY-MM-DD_to_YYYY-MM-DD.json
```

Example:

```txt
memory/threads-history/2026-05-11_to_2026-05-17.json
```

Each file uses a Monday–Sunday week range based on WIB / Asia Jakarta time.

Example structure:

```json
{
  "weekStart": "2026-05-11",
  "weekEnd": "2026-05-17",
  "posts": [
    {
      "timestamp": "2026-05-15 21:40 WIB",
      "theme": "CV ditolak karena terlalu satu untuk semua dan tidak disesuaikan ke jobdesc",
      "angle": "CV yang sama untuk semua lowongan membuat recruiter sulit melihat relevansi",
      "hook": "CV ditolak bukan selalu karena lo kurang pengalaman.",
      "keywords": ["CV", "CV ditolak", "tailor CV", "jobdesc"],
      "scheduleId": "6a072067cbf965200ba6d5e6",
      "postId": "optional-if-available"
    }
  ]
}
```

ThreadPilot intentionally stores only metadata so the memory stays small and useful.

---

## Helper Script

The weekly history is managed by:

```txt
scripts/threads_history.py
```

The script:

- validates timestamp format
- calculates Monday–Sunday week range
- creates weekly JSON files if missing
- appends post metadata
- sorts posts by timestamp
- avoids simple duplicate metadata entries
- keeps JSON valid and formatted

Usage example:

```bash
python3 scripts/threads_history.py -i post_metadata.json
```

Input example:

```json
{
  "timestamp": "2026-05-15 21:40 WIB",
  "theme": "CV ditolak karena terlalu satu untuk semua",
  "angle": "CV perlu disesuaikan dengan jobdesc agar relevansinya jelas",
  "hook": "CV ditolak bukan selalu karena lo kurang pengalaman.",
  "keywords": ["CV", "jobdesc", "recruiter POV"],
  "scheduleId": "schedule-id-from-repliz"
}
```

---

## Repliz Integration

ThreadPilot uses the Repliz API to schedule content to Threads.

Required environment variables:

```bash
REPLIZ_ACCESS_KEY="your-access-key"
REPLIZ_SECRET_KEY="your-secret-key"
```

In this workspace, credentials are loaded from:

```txt
~/.openclaw/.env
```

The connected demo Threads account is:

```txt
@marlinania56
```

---

## Threads Limit

Threads has a 500-character limit.

ThreadPilot follows this rule:

- single post: max 500 characters
- nested thread: every segment/reply must be max 500 characters

If content is longer than 500 characters, it should be shortened or split into nested segments.

---

## Tech Stack

- **Codex with GPT-5.5** — main AI coding and agent workflow assistant
- **OpenClaw** — agent runtime and workspace environment
- **Repliz API** — social media scheduling API
- **Threads** — target social media platform
- **Python** — helper script for weekly history management
- **JSON** — lightweight content memory storage
- **Markdown** — persona and workflow documentation
- **Telegram** — chat interface for controlling and testing the agent
- **Bash / curl** — API testing and integration checks

---

## Workspace Files

Important files:

```txt
SOUL.md                         # persona, tone, content pillars
IDENTITY.md                     # assistant/persona identity
USER.md                         # user and project context
AGENTS.md                       # workspace workflow rules
TOOLS.md                        # Repliz/Threads setup notes
scripts/threads_history.py      # weekly history helper script
memory/threads-history/*.json   # weekly content metadata
submission/threadpilot_pitch_deck.pdf # hackathon pitch deck
```

---

## Example Report

After scheduling a post, ThreadPilot reports:

```txt
Tema: CV ditolak karena terlalu satu untuk semua dan tidak disesuaikan ke jobdesc
Schedule ID: 6a072067cbf965200ba6d5e6
Status: berhasil dijadwalkan ke Threads @marlinania56 untuk 21:40 WIB
File memory: memory/threads-history/2026-05-11_to_2026-05-17.json
```

If something fails, the agent reports the issue and solution separately, for example:

```txt
Status: gagal
Masalah: Repliz credential tidak terbaca
Solusi: pastikan REPLIZ_ACCESS_KEY dan REPLIZ_SECRET_KEY ada di ~/.openclaw/.env
```

---

## Project Goal

ThreadPilot is not just a caption generator.

It is a lightweight social media agent that combines:

- persona-aware writing
- scheduling automation
- weekly content memory
- duplicate prevention
- platform guardrails
- operational reporting

The goal is to help creators publish consistently without sounding repetitive.

---

## Hackathon Notes

**Project name:** ThreadPilot

**Elevator pitch:**  
AI social media agent that creates, schedules, and tracks Threads content while preventing duplicate ideas week by week.

**AI model used:** Codex with GPT-5.5
