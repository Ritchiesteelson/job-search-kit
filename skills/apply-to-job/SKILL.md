---
name: apply-to-job
description: Prepare and send one job application. Tailors the CV and cover letter from the master CV, checks them for ATS, makes upload ready PDFs, then fills the application with the person and submits only after they say yes. Use when they say "apply to <job>" or "apply for this".
---

# Apply to a job

## Browser safety (always)
- Use only the browser pane inside the Claude app on this computer.
- Never use a browser on another computer. If you must use the Chrome extension, first call `list_connected_browsers` and pick (`select_browser`) only the one with `onThisComputer: true`.
- If no browser is on this computer, or more than one is, stop and ask the person which one is theirs. Never guess.

Read `CLAUDE.md`, `profile/my-profile.md`, `profile/master-cv.md` and the job's entry in `applications/data.js` first.

## 1. Get the job ad
1. Open the job link in the built in browser pane and save the full ad text to `applications/<company>-<role>/job-ad.md` (lower case, words joined with hyphens for the folder name).
2. Summarise in 4 lines: what they want, must have skills, salary and location, closing date.
3. Give an honest fit view. If there is a real gap (a must have skill they do not have, on site when they want remote, a roster they cannot do), say so and ask whether to continue.

STOP. Wait for a yes to tailor.

## 2. Tailor (use the agents)
1. **cv-tailor** writes `cv.md` in the job folder from the master CV.
2. **cover-letter-writer** writes `cover-letter.md`.
3. **ats-checker** scores both against the ad and writes `ats-report.md`. Aim for 80 or more. Fix gaps only with true facts; if a keyword is not true for them, leave it out and say so.
4. Show the person the score, the main changes, and anything you were unsure about. Ask them to read both.

STOP. Revise until they approve.

## 3. Make the PDFs
Run `powershell -File tools\make_pdfs.ps1 applications\<job-folder> "<Full Name>"`. This makes `<Full Name> CV.pdf` and `<Full Name> Cover Letter.pdf`. If Word or Python is missing, use the .docx files instead.

## 4. Apply together
1. Open the application page in the browser pane. Ask them to sign in themselves if needed.
2. File uploads: the browser tools cannot pick files from their computer, so ask them to upload the two PDFs and say "uploaded".
3. Fill the form fields from `profile/my-profile.md`. For screening questions (salary, notice period, right to work, years of experience, sensitive questions such as health, criminal record, gender or ethnicity), ask them for each answer; never guess.
4. Before the final Submit, show a short summary of everything entered and ask: "Ready to submit?"
5. Click Submit only after a clear yes. Check the confirmation page.

## 5. Update the tracker
Set status "Applied", `dateApplied` today, the salary asked, and a next step with a follow up date 7 days later. Set `updated` to today. Confirm in one line and give the next step.
