# Your optional learning journal

A journal makes it easier to see how your understanding changes. Write in Hindi or English, in your own words. You can use notes anywhere; the JSON format below is only needed for the optional automatic progress overview. Code and notebooks do not need to be submitted.

Create a folder such as `students/river` (replace river with your alias) in your own repository. Copy [submission-template.json](submission-template.json) to `students/river/week-01.json`, changing the number for each exercise. Your repository belongs to you; commit and push when you want to save or share progress. You can work through milestones at your own pace or revisit one later.

Fields:

- `week`: exercise number, 1–12, matching the filename. For example, exercise 5 is part of milestone 2 and uses `week-05.json` regardless of the calendar week.
- `status`: `in_progress`, `completed` or `blocked`. A blocker is an opportunity to note your next step, not a failure.
- `experiment`: what you tried and any important setup.
- `results`: a small object such as `{"baseline_accuracy": 0.65, "test_examples": 100}`. Numbers, strings and an empty object are accepted. If you haven't run the experiment yet, leave it empty; never invent results.
- `intuition`: what you think is happening and why, in your own words.
- `reflection`: what surprised you, what you would change, or where you got stuck.
- `evidence`: optional setup details such as the model or device, or an optional link. Avoid private links in a public repository.

Fields other than `week` and `status` may be empty while you are working. Update the file as your understanding develops. From the downloaded repository folder, run `python3 check_progress.py --track 8` (or `--track 12`) for a personal overview. It shows not-started exercises without treating them as errors and flags malformed files so you can fix their format. It cannot judge understanding or verify results. There are no deadlines or required check-ins. GitHub Actions is not configured yet.
