# Facilitator notes

The internship has six milestones. Encourage students to revisit experiments and explain their observations in their own words.

Each learner can create an independent repository and optionally save results in a journal. After saving a journal entry, `python check_progress.py` shows each exercise as not started, in progress, blocked or completed as reported by the learner. These labels are self-reported, not an assessment of understanding. Journal entries and code submission are optional; a learner may use private notes instead. Public repositories expose results to everyone.

For learners who voluntarily share public repositories, the existing [optional collector](collect_results.py) can create a consolidated view when useful. Copy [the example roster](roster.example.json), set each entry’s alias to its folder name under `students/` (omit alias for older `submissions/` journals), list the shared repositories, and run `python collect_results.py --roster roster.json --output progress.md`. The `last_exercise` value in that optional technical format sets the highest exercise to fetch. A 404 may indicate a missing file, wrong branch or inaccessible repository. The collector does not execute student code or verify results, and supports public repositories only. The collection script can be run manually; GitHub Actions is not configured yet. No roster or scheduled monitoring is needed for the learning journey.

Each exercise has a CPU route, including FLAN-T5-small inference in exercise 6 and real LoRA fine-tuning in exercise 10. Ask interns to show the exact passage, question and generated response before interpreting an accuracy score. [Compute setup](COMPUTE_GUIDE.md) explains Colab and GPU limits. When discussing work, focus on the learner's reasoning, observed results and questions, not raw scores across different datasets or hardware.

Review worksheet and third-party licenses before publishing. The original worksheets are referenced, not redistributed here.
