# Test Log — AI-51

Run the tests below before submission and replace each `NOT RUN` with `PASS` or `FAIL`, plus a short observation. Do not claim a test passed until you have actually run it.

| # | Test input / scenario | Expected result | Status | Observation |
|---|---|---|---|---|
| 1 | Upload the supplied 40-row sample CSV | Preview loads and required columns are accepted | NOT RUN | |
| 2 | Upload an empty CSV | Clear empty-file error | NOT RUN | |
| 3 | Upload CSV missing `transcript` | Missing-column error | NOT RUN | |
| 4 | Upload CSV with blank transcripts | Clear transcript validation error | NOT RUN | |
| 5 | Select a normal call and analyse | Three-point summary, checklist and coaching tip display | NOT RUN | |
| 6 | AI returns Yes with an exact quote | Yes is retained | NOT RUN | |
| 7 | AI returns Yes with a paraphrased/non-matching quote | Item is changed to No | NOT RUN | |
| 8 | Very short transcript | App handles the response without crashing | NOT RUN | |
| 9 | Transcript with crosstalk / missing speaker labels | App handles the response; uncertain items should be No | NOT RUN | |
| 10 | Remove or invalidate the API key | Clear API-key / API error message | NOT RUN | |

## Prompt improvement and re-test

- Original prompt: initial prompt files supplied in `prompts/`.
- One prompt change made: NOT YET RECORDED.
- Re-test result: NOT YET RECORDED.
- Honest conclusion: complete this section after testing and record whether the change helped.
