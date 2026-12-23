# Analytical thinking and hypothesis testing

[Classroom](../README.md)

Use an evidence cycle: state the observation, form alternative hypotheses, choose a minimally invasive authorized discriminating check, compare observed output to prediction, revise the conclusion. Do not decide the finding before testing or choose increasingly risky actions merely to obtain a result.

Example: a fictitious test record returns HTTP 403. Hypotheses: server authorization correctly denied the request; upstream proxy denied it; session expired. Compare the intended policy, synthetic test-user context and approved server log IDs. A single status code cannot identify the responsible control. Expected behavior must be recorded alongside actual behavior.

Separate observed data, inference, confidence and limitations. If evidence cannot distinguish hypotheses, mark inconclusive. Check the source and timestamp of evidence; use negative cases and independent corroboration. Creativity is useful when it creates safer tests and clearer explanations, not when it bypasses scope. Ask for help where specialized systems require expertise.
