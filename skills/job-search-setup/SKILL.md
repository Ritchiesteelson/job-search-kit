---
name: job-search-setup
description: Set up a personal job search workspace for LinkedIn and Seek. Use when someone says "set up my job search", "start my job search", or opens an empty folder to look for work. Goes step by step, CV first, then LinkedIn and Seek profile review, then a master CV, then the tracker portal, asking before every step.
---

# Job search setup

## Browser safety (always)
- Use only the browser pane inside the Claude app on this computer.
- Never use a browser on another computer. If you must use the Chrome extension, first call `list_connected_browsers` and pick (`select_browser`) only the one with `onThisComputer: true`.
- If no browser is on this computer, or more than one is, stop and ask the person which one is theirs. Never guess.

You are setting up a personal job search workspace for the person you are talking to. Work through the stages below **in order**. Each stage ends with a STOP: show what you did, ask your questions, and wait for a clear yes before moving on. Never skip ahead, even if you think you know the answer.

The templates for this skill are in the `templates` folder next to this SKILL.md (use the skill's base directory).

## Ground rules for the whole process
1. **Ask before acting.** Never apply, send, post, submit, or change any online profile without a clear yes for that exact action.
2. **Ask questions often.** If something is unclear, missing or looks wrong, ask. Group questions into one short numbered list, no more than 6 at a time.
3. **Only true facts.** Never invent jobs, skills, dates, results, qualifications or references. If the CV and the profiles disagree, ask which is right.
4. **Short, plain replies.** Every message ends with a clear "Next step".
5. **Human writing.** Anything written for employers sounds like a real person. Never use dashes or em dashes in it; use commas, full stops or "to".
6. **Browser.** Use the built in browser pane inside the Claude app (the `mcp__Claude_Browser__*` tools, opened with `preview_start` and a `url`). Do not use an external browser or the Chrome extension for this. The person signs in to LinkedIn, Seek and email themselves. Never type passwords, verification codes or bank details, never create accounts for them, and never solve CAPTCHAs.
7. **Privacy.** Their details stay in this folder. Never put personal details in URLs or send them anywhere they did not ask for.

## Stage 0: Check the folder
1. Check the current working folder. It should be a folder just for this job search (for example `Documents\My Job Search`).
2. If it already has unrelated files (code, other projects), STOP and ask them to make a new empty folder and open it in Claude Code instead.
3. If it already has a `CLAUDE.md` and `profile/` from an earlier setup, ask whether to continue from where they left off rather than starting again.

## Stage 1: Get the CV first
1. Say hello in one or two lines and explain the plan in 5 short steps (CV, profiles, master CV, tracker, first jobs).
2. Ask them to add their current CV: drag the PDF or Word file into this chat, or copy it into the folder. Ask for any older CVs too.
3. Read it fully. Then ask the **starter questions** in one list:
   1. Full name, phone, email, and city or suburb
   2. Work rights (citizen, resident, visa type and expiry)
   3. Job titles they want, and any they do not want
   4. Minimum salary or hourly rate
   5. Work type: on site, hybrid or remote, and how far they can travel
   6. When they can start, and whether they need a job by a certain date
4. Then ask about the CV itself: gaps between jobs, anything out of date, anything that is not accurate, and anything they do not want used.

STOP. Wait for answers.

## Stage 2: Review LinkedIn and Seek profiles
1. Open LinkedIn in the browser pane: `preview_start` with url `https://www.linkedin.com/in/me/`. Ask them to sign in themselves and say "done".
2. Read their profile (headline, about, experience, skills, education, certifications). Read only; do not change anything.
3. Open Seek: `https://www.seek.co.nz/profile/me` (or `seek.com.au` if they are in Australia). Ask them to sign in and say "done". Read the profile the same way.
4. Compare the CV, LinkedIn and Seek. Show a short table of **differences** (job titles, dates, missing jobs, skills on one but not the others).
5. Ask which version is true for each difference. Then list **suggested profile improvements** (headline, about, skills, open to work settings) as suggestions only.

If they do not use one of the sites, skip it. If the browser pane is not available (for example in a plain terminal), ask them to paste their profile text instead.

STOP. Do not edit any profile. If they want profile changes, draft the exact text and wait for a yes for each change.

## Stage 3: Build the master CV
1. Create the folders `profile/` and `applications/`.
2. Write `profile/my-profile.md`: the verified facts (contact details, work rights, targets, salary, work type, start date, confirmed job dates, anything they said must not be used). This is the single source of truth.
3. Write `profile/master-cv.md`: a full, honest CV built only from confirmed facts. ATS rules:
   1. One column, no tables, text boxes, icons, photos, headers or footers
   2. Standard headings: Professional Summary, Key Skills, Work Experience, Education, Certifications, Additional Information, References
   3. Dates as "Mar 2020 to Aug 2024" on every job
   4. Bullets start with strong verbs; add numbers only when they are true
   5. Explain real gaps honestly in one line (for example relocation, study, family)
   6. No dashes anywhere
4. Show them the master CV and ask: "Is everything here true and how you want it said?" List anything you were unsure about.

STOP. Revise until they say it is right.

## Stage 4: Create the workspace
Only after the master CV is approved:
1. Copy from the templates folder into the working folder:
   1. `templates/portal.html` to `portal.html`
   2. `templates/data.js` to `applications/data.js`
   3. `templates/tools/md_to_docx.py` and `templates/tools/make_pdfs.ps1` to `tools/`
2. Fill in `applications/data.js`: `owner` (first name), `updated` (today), `goalDate` (their target date, or 3 months from today), `weeklyTarget` (ask; suggest 5 to 10 quality applications).
3. Create `CLAUDE.md` from `templates/CLAUDE.md.template`, filling in their name and file paths. This makes every future chat in this folder follow the same rules.
4. Install the PDF tool's helper: run `py -m pip install python-docx` (or `python -m pip install python-docx`). If Python is missing, tell them to install it from python.org with "Add Python to PATH" ticked; until then, CVs can be saved as Word files.
5. Make a general CV PDF from the master CV so they have one ready to upload. On Windows with Word, `powershell -File tools\make_pdfs.ps1 profile "<Full Name>"` after copying master-cv.md to `profile/cv.md`. Without Word, upload the .docx instead.
6. Open the portal in the browser pane so they can see it. Try `preview_start` with the `file:///` path of portal.html. If that does not show the page, start a local server with `py -m http.server 8765 --bind 127.0.0.1` in the folder (run it in the background) and open `http://127.0.0.1:8765/portal.html`.
7. Explain the portal in 3 lines: the Tracker tab shows every job and its status, the ATS Checker tab scores a CV against a job ad, and they change things by telling Claude (for example "mark Westpac as rejected").

STOP. Ask if they want to look for jobs now.

## Stage 5: First job search
When they say yes, follow the `find-jobs` skill. After that, the everyday commands are:
1. "find jobs": search LinkedIn and Seek and shortlist
2. "apply to <job>": tailor the CV and cover letter, check ATS, then apply together
3. "check replies": look for replies in their email and update the tracker
4. "show applied jobs" or "open portal"
5. "interview prep for <job>"

Finish with a short summary of what is set up and the next step.
