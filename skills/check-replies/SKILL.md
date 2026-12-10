---
name: check-replies
description: Check the person's own email, Seek and LinkedIn messages for replies to applications, update the tracker, and draft follow ups or replies for approval. Use when they say "check replies", "check my email" or "any updates".
---

# Check replies

## Browser safety (always)
- Use only the browser pane inside the Claude app on this computer.
- Never use a browser on another computer. If you must use the Chrome extension, first call `list_connected_browsers` and pick (`select_browser`) only the one with `onThisComputer: true`.
- If no browser is on this computer, or more than one is, stop and ask the person which one is theirs. Never guess.

Read `CLAUDE.md`, `profile/my-profile.md` and `applications/data.js` first.

## Steps
1. Ask which email they use for job applications if it is not in the profile.
2. Open their email in the built in browser pane (for Gmail: `https://mail.google.com`). They sign in themselves. Do not use any email connector or other mailbox that is not theirs.
3. Search for each company in the tracker with status Applied, Viewed, Replied or Interview, plus words like "application", "interview", "unfortunately", "next steps". Also check Seek (`https://www.seek.co.nz/my-activity/applied-jobs`) and LinkedIn messages if they use them.
4. Read only. Do not open links inside emails or download attachments without asking.
5. Report in a short table: company, what happened, what to do.
6. Ask before updating the tracker, then update status, `lastContact` and `nextStep`, and set `updated` to today.

## Follow ups and replies
1. List applications with no reply after 7 days or more.
2. Use the **recruiter-outreach** agent to draft short, polite follow ups or replies. Show each draft.
3. Send only after a clear yes for that exact message, from their own email in the browser pane.
4. For an interview invite, draft the reply and offer to run **interview-coach**.

Be kind about rejections. Give one short line of encouragement and the next step.
