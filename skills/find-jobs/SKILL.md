---
name: find-jobs
description: Search LinkedIn and Seek for jobs that match the person's profile, shortlist the best ones with honest reasons, and add the chosen ones to the tracker. Use when they say "find jobs", "search jobs" or "any new jobs".
---

# Find jobs

## Browser safety (always)
- Use only the browser pane inside the Claude app on this computer.
- Never use a browser on another computer. If you must use the Chrome extension, first call `list_connected_browsers` and pick (`select_browser`) only the one with `onThisComputer: true`.
- If no browser is on this computer, or more than one is, stop and ask the person which one is theirs. Never guess.

Read `CLAUDE.md`, `profile/my-profile.md`, `profile/master-cv.md` and `applications/data.js` first. If they do not exist, run the `job-search-setup` skill instead.

## Steps
1. Confirm the search in one line: job titles, location, work type and minimum salary from the profile. Ask if anything changed this week.
2. Use the built in browser pane (`mcp__Claude_Browser__*` tools), not an external browser. Open Seek and LinkedIn Jobs. The person must already be signed in; if not, ask them to sign in and say "done".
   1. Seek: `https://www.seek.co.nz/<job-title>-jobs/in-<location>` and use the filters for work type, salary and listed date (last 7 days first).
   2. LinkedIn: `https://www.linkedin.com/jobs/search/?keywords=<title>&location=<location>` with the date posted filter.
   3. Read listings as text (`get_page_text` or `read_page`) rather than screenshots.
3. Skip jobs already in `applications/data.js`, jobs below their minimum salary, jobs that need work rights they do not have, and jobs that clearly need skills they do not have.
4. Shortlist the best 5 to 8. For each, give: company, role, location and work type, salary if shown, closing date, a fit score out of 10, and one honest line on why it fits and one on the biggest gap.
5. Be honest about chances. If they are a long shot, say so kindly.

STOP. Ask which ones to add to the tracker and which to apply for.

6. Add the chosen ones to `applications/data.js` with status "Found", `dateFound` today, link, source, work type, salary and a next step. Set `updated` to today.
7. End with the next step (usually "say apply to <job> and I'll tailor your CV").

Never click Apply, Easy Apply, Save or Follow on their behalf without a yes for that exact action.
