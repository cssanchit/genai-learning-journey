# Student journals

For a public journal, fork this repository to your GitHub account. In your fork, select **Add file → Create new file** and enter a path such as `students/river/exercise-01.json`. Replace `river` with your own unused alias (letters, digits, hyphens or underscores). Paste the [blank journal entry](../submission-template.json), fill it in and select **Commit changes**. For private notes, download the repository and use the same folder layout locally. Update the filename and the exercise number for each exercise.

Here is a worked example for the sentence “Lab-2 opens.” Replace it with your own experiment and observations.

```json
{
  "exercise": 1,
  "status": "in_progress",
  "experiment": "I compared whitespace splitting with separating words and punctuation.",
  "results": {"whitespace_tokens": 2, "words_and_punctuation_tokens": 5},
  "intuition": "The hyphen and period become separate tokens. The sentence stayed the same, but the second tokenizer needs more positions to represent it."
}
```

Write in Hindi or English. If you want to share your journal here, open a pull request containing only your alias folder. Entries shared here are public. You can also keep your notes in a private copy. [Journal fields and local checker](../SUBMISSIONS.md)
