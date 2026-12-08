# Facilitator notes

This is a voluntary, self-paced learning journey. The 8- and 12-milestone paths are suggested sequences; students can pause, spend longer on a concept or explore further. Encourage questions, experimentation and honest reflection. There is no required attendance tracking, grading, deadline, roster or central acceptance process.

Each learner can create an independent repository and optionally save results in a journal. After saving a journal entry, `python check_progress.py` shows each milestone as not started, in progress, blocked or completed as reported by the learner. These labels are self-reported, not an assessment of understanding. Journal entries and code submission are optional; a learner may use private notes instead. Public repositories expose results to everyone.

For learners who voluntarily share public repositories, the existing [optional collector](collect_results.py) can create a consolidated view when useful. Copy [the example roster](roster.example.json), set each entry’s alias to its folder name under `students/` (omit alias for older `submissions/` journals), list the shared repositories, and run `python collect_results.py --roster roster.json --output progress.md`. The `expected_week` value in that optional technical format sets the highest milestone to fetch, not a deadline. A 404 may indicate a missing file, wrong branch or inaccessible repository. The collector does not execute student code or verify results, and supports public repositories only. The collection script can be run manually; GitHub Actions is not configured yet. No roster or scheduled monitoring is needed for the learning journey.

Each milestone has a CPU route, including a toy low-rank adapter in milestone 10. This is a learning demonstration rather than LLM fine-tuning. [Compute setup](COMPUTE_GUIDE.md) explains Colab and GPU limits. When discussing work, focus on the learner's reasoning, observed results and questions, not raw scores across different datasets or hardware.

Review worksheet and third-party licenses before publishing. The original worksheets are referenced, not redistributed here.
