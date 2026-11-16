// Job tracker data. Claude updates this file; portal.html reads it.
// status: Found, Applied, Viewed, Replied, Interview, Offer, Rejected, Withdrawn
// dates: YYYY-MM-DD, leave "" if unknown
window.TRACKER = {
  owner: "",
  updated: "",
  goalDate: "",
  weeklyTarget: 8,
  jobs: [
    // Example entry (copy this shape for each job):
    // {
    //   id: "company-role",
    //   company: "Company name",
    //   role: "Job title",
    //   source: "Seek",            // Seek, LinkedIn, company site, recruiter
    //   link: "https://...",
    //   workType: "Hybrid",        // On site, Hybrid, Remote
    //   salary: "",
    //   status: "Found",
    //   dateFound: "2026-01-01",
    //   dateApplied: "",
    //   lastContact: "",
    //   nextStep: "Review and decide",
    //   notes: ""
    // }
  ]
};
