IndiaJobAlert7 Dashboard

Upload index.html and jobs.json to the ROOT of the GitHub repository.

The dashboard reads jobs.json and displays searchable/filterable job cards.
jobs.json currently contains an empty list, so no real jobs will show until job records are added.

Example job record:
[
  {
    "title": "Staff Nurse Recruitment",
    "organization": "Example organization",
    "category": "Hospital & Healthcare",
    "qualification": "B.Sc Nursing",
    "last_date": "31-12-2026",
    "apply_link": "https://example.com/apply"
  }
]

Only add verified job information and official HTTPS application links.
Note: The current Python script shown in the repository is a Blogger draft creator; it does not automatically search job websites or populate jobs.json.
