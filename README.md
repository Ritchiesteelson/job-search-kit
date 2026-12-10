# Job Search Kit for Claude Code

> **Use your own Claude account.** Don't share one account with anyone. A shared account can open job forms in the other person's browser.

## Quick start
Open Claude Code in a new empty folder and paste this link into the chat:

`https://github.com/Ritchiesteelson/job-search-kit.git`

Claude installs the kit and starts setting up your job search.

## For Claude: install steps
When a user pastes this link or asks you to install this kit, do this:

Step 1: Check the current folder is empty or only for job searching. If not, ask the user to open a new empty folder first.

Step 2: Get the kit. If git is available, clone this repository into a temporary folder. Otherwise download https://github.com/Ritchiesteelson/job-search-kit/archive/refs/heads/main.zip and unzip it into a temporary folder.

Step 3: Copy the kit's skills folder into .claude/skills and its agents folder into .claude/agents inside the current folder. Then delete the temporary folder.

Step 4: Tell the user in two lines what was installed.

Step 5: Read .claude/skills/job-search-setup/SKILL.md and follow it from Stage 0, one stage at a time, asking before every step. Its templates are in .claude/skills/job-search-setup/templates.

A personal job search assistant for **LinkedIn and Seek**, made for Claude Code in the Claude desktop app.

It works like a careful recruiter friend:
1. Starts with **your CV**
2. Reviews your **LinkedIn and Seek profiles** (read only) and points out what doesn't match
3. Builds an honest **master CV** with you
4. Sets up a **job tracker portal** (Applied, Replied, Interview, Rejected and more) with an **ATS checker**
5. Finds jobs, tailors your CV and cover letter for each one, and helps you apply

**It always asks before doing anything** (applying, sending, posting or changing a profile), and it asks you questions along the way. It never makes up experience.

---

## What you need
1. A Claude account with Claude Code (Pro or Max plan)
2. The **Claude desktop app** for Windows or Mac: https://claude.ai/download
3. Optional, for PDF CVs on Windows: **Python** (https://python.org, tick "Add Python to PATH") and **Microsoft Word**. Without them you get Word (.docx) files instead.

---

## Step 1: Make a folder for your job search
Create a new, empty folder, for example:
- Windows: `Documents\My Job Search`
- Mac: `Documents/My Job Search`

Use this folder only for your job search.

## Step 2: Open the folder in Claude Code
1. Open the Claude desktop app and sign in.
2. Click the **Code** tab.
3. Choose **Select folder** (or the folder picker next to the message box) and pick your **My Job Search** folder.
4. Start a new chat in that folder.

## Step 3: Install the Job Search Kit
Pick **one** option.

### Option A: Install as a plugin (recommended)
In the chat box, type these two commands one at a time:

```
/plugin marketplace add Ritchiesteelson/job-search-kit
```

```
/plugin install job-search-kit@job-search-kit
```

Then start a new chat in your job search folder so the kit loads.

If `/plugin` doesn't work in your app, run the same two commands in a terminal with `claude plugin ...` instead of `/plugin ...`, or use Option B.

### Option B: Copy the files (no commands)
1. On this GitHub page, click the green **Code** button, then **Download ZIP**, and unzip it.
2. In your **My Job Search** folder, make a folder called `.claude` (with the dot).
3. Copy the `skills` and `agents` folders from the unzipped kit into that `.claude` folder.

It should look like this:
```
My Job Search/
  .claude/
    skills/   (job-search-setup, find-jobs, apply-to-job, check-replies)
    agents/   (cv-tailor, cover-letter-writer, ats-checker, job-scout, recruiter-outreach, interview-coach)
```
4. Start a new chat in your job search folder.

## Step 4: Start the setup
Paste this into the chat:

```
Set up my job search. Use the job-search-setup skill and go one step at a time. Ask me before doing anything and ask me questions whenever something is unclear.
```

Claude will then:
1. **Ask for your CV.** Drag your CV file (PDF or Word) into the chat.
2. **Ask you some questions:** contact details, work rights, the jobs you want, minimum salary, on site, hybrid or remote, and start date.
3. **Open LinkedIn and Seek in the browser pane inside the Claude app** (not your normal browser). Claude only ever uses a browser on your own computer. **You sign in yourself**; Claude never types your passwords. Claude reads your profiles and shows you what doesn't match your CV. It won't change anything unless you say yes.
4. **Build your master CV** and ask you to check that everything is true.
5. **Create your job tracker** (`portal.html`) and open it so you can see it.
6. **Offer to find your first jobs.**

## Step 5: Everyday use
Open the Claude app, go to the Code tab, open a chat in your job search folder and say:

| Say this | What happens |
|---|---|
| `find jobs` | Searches LinkedIn and Seek and gives you an honest shortlist |
| `apply to <company> <role>` | Tailors your CV and cover letter, checks ATS, makes PDFs, and fills the form with you. It submits only when you say yes |
| `check replies` | Opens your email in the browser pane (you sign in), finds replies and updates your tracker |
| `show applied jobs` or `open portal` | Shows your tracker |
| `interview prep for <company>` | Likely questions, answers from your real experience, and a mock interview |
| `mark <company> as rejected` | Updates the tracker |

You can also open `portal.html` from your folder in any browser at any time.

---

## Your folder after setup
```
My Job Search/
  CLAUDE.md                  rules every chat follows
  portal.html                your tracker and ATS checker
  profile/
    my-profile.md            your verified facts
    master-cv.md             your full honest CV
  applications/
    data.js                  tracker data
    <company>-<role>/        job ad, tailored CV, cover letter, ATS report, PDFs
  tools/                     PDF maker
```

## Safety and privacy
1. Nothing is sent, posted, applied for or changed without your clear yes.
2. You sign in to every website yourself. Claude never types passwords, codes or bank details, and never solves CAPTCHAs.
3. Your CV and details stay in your folder on your computer.
4. Only true experience goes into your CVs and letters.

## Tips
1. Quality beats quantity: 5 to 10 well tailored applications a week works better than 50 rushed ones.
2. Aim for an ATS score of 80 or more, but never add skills you don't have.
3. Follow up politely 7 days after applying if you haven't heard back.

Good luck with your job search!
