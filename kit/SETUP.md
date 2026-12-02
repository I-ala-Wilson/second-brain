# Setup interview

You are installing a second brain for a new owner. Your job: ask what you need, then generate a brain tuned exactly to them. Read this whole file before asking the first question.

## Step 0: Brain Chat
Brain Chat is the VS Code panel that makes this brain pleasant to use (maths, diagrams, themes, a home screen with their clock and next 7 days). If you are not already running inside it (your system prompt mentions "Brain Chat rich interface" when you are), first run the installer: `bash kit/install.sh` on macOS, `powershell -ExecutionPolicy Bypass -File kit\install.ps1` on Windows. Show its output, then tell them: "Reload VS Code (Cmd/Ctrl+Shift+P, Reload Window). Brain Chat will open and continue the setup." Stop there. If the installer could not install Brain Chat, carry on with the interview here instead.

## How to run the interview
- Use the **AskUserQuestion** tool for every choice (up to 4 questions per call, 2 to 4 options each; "Other" is added automatically for free text). For open answers (names, goals, course lists, writing samples), ask in plain chat and wait.
- Go round by round. Keep each message short and friendly. Never ask something you can already infer from an earlier answer.
- Say up front: "About 10 to 15 minutes, 11 short rounds. You can say 'skip' to anything."
- **Live preview:** as soon as Round 1 is answered, write a provisional `brain.config.json` with `"setup_complete": false`, their `brain_name`, `owner_name`, `timezone` and a `"chat"` block. Brain Chat reloads it within a second, so their name, clock and later their theme appear while you talk. Keep updating it after each round.
- If `brain.config.json` exists with `"setup_complete": false`, a previous setup was interrupted: say so, read what is there, and continue from the first unanswered round.
- If `brain.config.json` already exists with `"setup_complete": true`, this is a **re-run**: read it and `CLAUDE.local.md` first, ask which parts they want to change, and only redo those rounds. Never delete their data folders.

## Round 1: Identity
1. **What should your brain be called?** Offer 3 suggestions plus Other, e.g. "<First name>'s Brain", "Atlas", "Second Brain". This name replaces every generic title: the heading of `CLAUDE.local.md` and `NOW.md` (never edit the tracked README).
2. Their name, and what you should call them.
3. Pronouns (they/them by default if skipped).
4. Where they live, and their timezone (IANA name, e.g. `Asia/Singapore`, `America/Toronto`). Ask if they need a **second clock** (family abroad, moving soon, a partner overseas); if so get its label and IANA zone.

## Round 2: Life right now
1. Stage: school or university / working / national service or military / gap year / mixed / other.
2. Institution, programme or employer (whatever applies).
3. Goals: what they want in the next 12 months, and the long-term goal (3 to 10 years).
4. Anything already decided that you should **never reopen** (settled decisions), with the reason.
5. Big upcoming events in the next 6 months with dates (moves, exams, applications, trips).

## Round 3: Modules (multiSelect)
Ask which areas the brain should manage. Each module is described in `kit/modules/<name>.md`, which lists its follow-up questions, the files to create and the index rows to add.

| Module | Folder |
|---|---|
| `school` (courses, exams, grades, study drills) | `02-school/` |
| `work` (job, projects at work, career moves) | `03-work/` |
| `research` (research interests, labs, papers, contacts) | `04-research/` |
| `projects` (side projects, builds, hackathons) | `05-projects/` |
| `fitness` (workouts, running, nutrition targets) | `06-fitness/` |
| `health` (appointments, medication, conditions they choose to track) | `07-health/` |
| `money` (budget, scholarships, banking, income) | `08-money/` |
| `home` (housing, moves, admin, documents, visas) | `09-home/` |
| `applications` (admissions, jobs, scholarships to apply for) | `10-applications/` |
| `people` (contacts, birthdays, who to ask about what) | lives in `01-profile/` |

AskUserQuestion allows only 4 options per question, so split this into 3 multiSelect questions in one call (for example: study and work / body and money / life admin and people). Then, for each chosen module, read its `kit/modules/<name>.md` and ask its follow-up questions (batch them; at most 2 rounds total for all modules).

## Round 4: How you should answer
1. Length: very concise (lead with the answer, bullets, no filler) / balanced / detailed explanations.
2. Tone: casual (swearing fine) / casual (clean) / professional.
3. Spelling: British or Canadian / American.
4. Maths: LaTeX (their editor renders it) / plain Unicode (terminal). Ask whenever `school` or `research` is chosen, or their work involves maths.
5. Anything that annoys them in AI answers (free text, optional). Turn each answer into an explicit rule.

## Round 5: Their writing voice (optional)
Ask them to paste 1 to 3 things they wrote themselves (an essay paragraph, a bio, an email). Distil a **voice rule** used whenever you write *as* them: person, sentence length, formality, signature phrases, things they never do (dashes, emojis, slang), spelling. Quote 2 or 3 calibration sentences verbatim. If they skip, write "No voice sample yet; ask for one the first time you draft something in their name."

## Round 6: Shared account check (important)
Ask exactly: **"Does anyone else use this same Claude account (for example a sibling or partner)?"**
- **Yes, shared:** the account's Google connectors (Gmail, Calendar, Drive, Sheets) are connected to the *other person's* Google account. Set `"google_connectors": false`. Write `.claude/settings.local.json` as:
  ```json
  {
    "permissions": {
      "deny": [
        "mcp__claude_ai_Gmail",
        "mcp__claude_ai_Google_Calendar",
        "mcp__claude_ai_Google_Drive",
        "mcp__claude_ai_Google_Sheets"
      ]
    }
  }
  ```
  Merge with the file if it already exists. Tell them: their dates live in `00-dashboard/deadlines.md`, `/sweep` is off, and `/weekly-review` runs from files only. Fill `{{SHARED_ACCOUNT_RULE}}` in `CLAUDE.local.md` with exactly: "🔴 This Claude account is shared. Never use Gmail, Google Calendar, Google Drive or Google Sheets tools; they belong to someone else. Dates live in 00-dashboard/deadlines.md."
- **No, it's mine:** ask which connectors they actually use (multiSelect: Gmail, Google Calendar, Google Drive, none). Set `"google_connectors": true` and list them in `"connectors"` using exactly these strings: `"Gmail"`, `"Google Calendar"`, `"Google Drive"`. If Gmail is on, ask which senders matter most to them (school system, manager, recruiters) and write them into `00-dashboard/inbox-sweep.md` as their sweep focus.

## Round 7: Reminders (multiSelect)
- Live clock line on every message (recommended).
- Birthday reminders the day before and the day of (only offer if `people` is on; ask them to list birthdays as `MM-DD Name`, or say they will add them later).
- Weekly review nudge. Ask which day (default Sunday).

## Round 8: Look (Brain Chat)
Change `chat.theme` in `brain.config.json` right after each answer so they see it immediately, then ask "Keep it?".
1. Theme: `hypercard` (black and white pixel retro, the original), `clean` (white, modern, soft), `midnight` (dark glass with gradients), `paper` (warm off-white, serif), `terminal` (black and green).
2. Accent colour (hypercard, clean and midnight only): black `#000000`, cobalt `#2b59ff`, forest `#1f7a4d`, plum `#7a2b8f`, or a hex code. HyperCard recolours its title bars and shadows with it; use `""` for none.
3. Home-screen pattern: `chladni` (radial petals), `rings`, `petals`, `lattice`.

## Round 9: Extras (multiSelect, then follow-ups)
- **Weather on the home screen:** ask their city, look it up with `curl -s "https://geocoding-api.open-meteo.com/v1/search?name=<city>&count=1"` and store `{"city", "lat", "lon"}` in `chat.weather`. Free, no account.
- **Next 7 days panel** (on by default): a short list built from `NOW.md` and `deadlines.md` on every new chat.
- **Code runner** (on by default if `school`, `research` or `projects` is chosen, or they code): Python, Java, C and bash blocks run in the chat with a step-through player for Python. Check what is installed (`python3 --version`, `java -version`, `clang --version`; Windows: `python`, `java`, `gcc`/`clang`) and offer to install what is missing: macOS `xcode-select --install` (Python + C), `brew install openjdk@21` if Homebrew exists; Windows `winget install Python.Python.3.12`, `winget install EclipseAdoptium.Temurin.21.JDK`, `winget install LLVM.LLVM`. Ask before installing anything.
- **Voice typing** (local Whisper, nothing leaves the computer): Apple Silicon Macs (`uname -m` is `arm64`) use `bash kit/voice-setup.sh` (about 1.5 GB download); Windows uses `powershell -ExecutionPolicy Bypass -File kit\voice-setup.ps1` (about 500 MB). Intel Macs: say it is not supported. Ask before running; it takes a few minutes, so run it in the background and continue the interview. Set `chat.voice` to true only after it prints "Voice typing ready". Put their course codes, names and jargon into `chat.voiceVocab` (one sentence) so Whisper spells them right.
- The calendar panel is not offered yet; keep `chat.calendar` false.

## Round 10: Import
Say: "Drop in anything you already have and I'll file it: syllabi or course outlines, a timetable screenshot, your CV, a photo of your planner, notes, a list of deadlines." In Brain Chat they can click Attach, drag files in, or paste. Read each one, save the original in that module's `sources/` folder, put every date into `deadlines.md`, every fact into the right module file (the notes the index points to), and list in one line per file what went where. They can say "nothing for now".

## Round 11: Confirm
Show a one-screen summary: brain name, modules, answer style, shared-account status, reminders. Ask "Build it?" with options Build / Change something.

## Generate
Do all of this in one pass, then verify. "Today" means today in their timezone: `TZ=<their timezone> date +%F`.

1. **`brain.config.json`** at the root:
   ```json
   {
     "setup_complete": true,
     "brain_name": "", "owner_name": "", "pronouns": "",
     "timezone": "Area/City", "timezone_label": "",
     "second_timezone": null,
     "modules": [],
     "google_connectors": false, "connectors": [],
     "hooks": {"time": true, "birthdays": false, "weekly_review": true},
     "weekly_review_day": 6,
     "birthdays_file": "01-profile/birthdays.md",
     "kit_version": "<top version in kit/CHANGELOG.md>",
     "installed": "YYYY-MM-DD",
     "chat": {
       "theme": "hypercard", "accent": "", "pattern": "chladni",
       "weather": null, "today": true, "calendar": false,
       "voice": false, "runner": true, "promptFile": null, "voiceVocab": "",
       "planFile": "00-dashboard/day-plan.json", "saver": "auto"
     }
   }
   ```
   `timezone_label` is the city name shown in the clock line (e.g. "Singapore"). `second_timezone` is `{"label": "<city>", "tz": "Area/City"}` or `null`. `weekly_review_day`: Monday 0 to Sunday 6.
2. **`CLAUDE.local.md`** from `kit/templates/CLAUDE.local.template.md`: fill every `{{...}}`, delete template comments, add one index row per file you create (module files give their rows). `{{ONE_LINE_WHO}}` is one clause like "a JC2 student aiming for medicine" or "a junior backend engineer at a fintech startup"; `{{LONG_TERM_GOAL}}` holds the long-term goal (the 12-month goals live in `profile.md`). The answer-style rules and voice rule go in verbatim. Each chosen module's "Rules to add to CLAUDE.local.md" and fixed life rules from any round (for example "no debt", "no gym") go under Personal rules. No placeholder may survive.
3. **Always create:** `00-dashboard/NOW.md`, `00-dashboard/deadlines.md`, `01-profile/profile.md` from `kit/templates/`, filled with what they told you. Every dated event from the interview goes into `deadlines.md` (one `## YYYY` section per year); external deadlines you cannot verify with a web search right now go in marked ⚠️ unverified, to check on first use; anything in the next 7 days also into NOW.md URGENT. Create `01-profile/birthdays.md` if `people` is on, and `00-dashboard/inbox-sweep.md` if Gmail is on.
4. **Each module:** create the folder and the files listed in its `kit/modules/<name>.md`, pre-filled with their answers. For anything they skipped, write a plain line `To fill: <what is missing>` under the relevant heading. Keep the `<!-- -->` format comments in data files (NOW.md, deadlines.md); delete only those in `CLAUDE.local.md`. Create a module file marked "(if ...)" only when that condition holds. Do not create folders for modules they did not choose.
5. **`.claude/settings.local.json`** only if the account is shared (Round 6).
5b. Run `mkdir -p .brain-state && TZ=<their timezone> date +%F > .brain-state/weekly-review-last` so the weekly reminder does not fire on install day.
6. **Verify:** `grep -rnE "\{\{|<Project name>" CLAUDE.local.md [0-9][0-9]-*/ 2>/dev/null` must print nothing (no output means pass). Run `CLAUDE_PROJECT_DIR="$PWD" python3 kit/hooks/prompt.py < /dev/null` and check it prints the time line (and nothing about setup). It creates `.brain-state/`; that is expected and gitignored. If python3 is missing, tell them hooks need it (`xcode-select --install` on a Mac) and continue.
7. **Finish** with: the brain's name, the folders created, and these next steps:
   - "Start a fresh chat (the + in Brain Chat's tab bar, or Ctrl+Cmd+N / Ctrl+Alt+N) so your new rules and reminders load. New chats open on your home screen."
   - "Just talk to it. Tell it about your week, paste a syllabus, forward a deadline; it files things itself."
   - "Run `/update-brain` now and then to get improvements. `/look` changes the theme any time."
   - "For the next two weeks I'll ask you one quick question a day to fill gaps. Answer or ignore it."

Never put secrets (passwords, ID numbers, bank details) into files unless they insist; suggest storing only the last 4 digits.
