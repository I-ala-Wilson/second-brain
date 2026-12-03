# Kit changelog
Newest first. Each version lists what changed and the **Migration** steps `/update-brain` applies to existing brains.

## 1.2.1 (2026-12-03) · Brain Chat 0.2.5
- **Sign in without a terminal:** when Claude is signed out (first install, or the login expired), Brain Chat shows a "Sign in to Claude" card instead of an error. One button opens the Claude sign-in page in your browser; approve it there and come back. If the page shows a code, paste it into the card. Anything you typed while signed out is kept and sends by itself once you are in. `/login` (switch accounts) and `/logout` now work inside Brain Chat.
- **Migration:** none. Run the Brain Chat step in /update-brain.

## 1.2.0 (2026-12-02) · Brain Chat 0.2.4
- **Saver mode for Pro plans** (Max and other plans are unchanged). Brain Chat detects a Pro account by itself and then: starts each chat on Sonnet and moves to Opus only for hard turns (proofs, worked problems, debugging, long writing, planning), dropping back after three easy turns; paces usage across the 5-hour window, stepping down to Sonnet only (or Haiku for easy questions) with shorter thinking whenever usage runs ahead of the clock, so a session lasts the full 5 hours; thinks less on easy turns; compacts long chats earlier; suggests a fresh chat when one gets long; and follows token rules (no subagents unless asked, grep before reading, long imports kept in full in `sources/` with a page map in the notes, so the right pages are read instead of the whole file). A Read hook stops whole-file reads of big files and PDFs in saver mode. Override with `"saver": true` or `false` in the `chat` block. Picking a model with `/model` turns auto switching off for that chat.
- **Day plan:** tell the brain your schedule for today and Brain Chat shows it as a timeline on the home screen and a Now / Next strip in every chat; the prompt hook keeps the current block in view.
- **Answer timer:** when the brain asks you a drill or practice question, a countdown bar shows under the reply with a soft chime if you drift.
- Background jobs sit in a small tile beside the text box; diagram and widget rendering fixes.
- **Smarter file structure** (all plans): the index names every file and what is in it, files split at 250 lines into a folder with an `INDEX.md`, long files start with a `Contents:` line, imports are kept in full in `sources/` with a page map in the notes, and NOW.md stays under 60 lines. Fewer searches and smaller reads.
- **Usage meter:** Brain Chat's title bar shows how much of the 5-hour limit is used and when it resets.
- `git pull` alone is now enough: the prompt hook notices the new kit version and applies the update on the next message.
- **Migration:** in `brain.config.json`, add `"planFile": "00-dashboard/day-plan.json"` and `"saver": "auto"` to the `chat` block if missing. Run the Brain Chat step in /update-brain. Then tidy the brain once (move and split only; never delete or shorten any content) to the new File structure rules in `CLAUDE.md`: split any file over 250 lines, add `Contents:` lines to files over 100 lines, move imports into `sources/` and add a page map to the notes, move finished NOW.md items to the archive, and make sure every file has an accurate index row. Tell them in one line that Pro accounts now get saver mode automatically and that they can tell the brain their plan for the day.

## 1.1.2 (2026-11-18) · Brain Chat 0.2.2
- The permission-mode picker is now a themed menu with a short description of each mode.
- **Migration:** none. Run the Brain Chat step in /update-brain.

## 1.1.1 (2026-11-18) · Brain Chat 0.2.1
- Brain Chat tabs use the pixel mushroom icon.
- **Migration:** remove `chat.icon` from `brain.config.json` if present. Run the Brain Chat step in /update-brain.

## 1.1.0 (2026-11-18) · Brain Chat 0.2.0
- Brain Chat (the VS Code panel) ships with the kit: `kit/install.sh` / `kit/install.ps1` install it, and it opens by itself on a fresh clone and starts setup.
- Five themes (hypercard, clean, midnight, paper, terminal), accent colours, four home-screen patterns, weather, Next 7 days panel, code runner, local voice typing (`kit/voice-setup.*`). Windows supported.
- Setup gains Look, Extras and Import rounds and resumes if interrupted. Two-week onboarding: one gap-filling question a day. Brain learns rules from corrections. `/look` command.
- **Migration:** add `"setup_complete": true` and this block to `brain.config.json` if missing: `"chat": {"theme": "hypercard", "accent": "", "pattern": "chladni", "weather": null, "today": true, "calendar": false, "voice": false, "runner": true, "promptFile": null, "voiceVocab": ""}`. Then offer `/look` and ask for their city for weather. Run the Brain Chat step in /update-brain.

## 1.0.0 (2026-11-18)
- First release: setup interview, 10 modules, shared-account Google lockout, prompt hook (clock, birthdays, weekly review), `/setup`, `/weekly-review`, `/sweep`, `/update-brain`.
- **Migration:** none.
