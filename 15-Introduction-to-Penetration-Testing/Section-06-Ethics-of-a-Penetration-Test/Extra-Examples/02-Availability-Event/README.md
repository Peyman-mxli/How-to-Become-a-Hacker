# Stop and escalate

[Examples index](../README.md) | [Classroom](../../README.md)

Scenario: agreed staging latency threshold is 500 ms; a fictional service dashboard shows 640 ms during a test.
1. Note timestamp, metric and source, and stop the simulated test.
2. Draft an alert to the designated contact: observed 640 ms, threshold 500 ms, causality unknown.
3. Document the owner's acknowledgement as pending rather than inventing a reply.
4. State restart conditions (owner approval, stable monitoring, revised method if needed).

Expected decision: STOP. The metric is an observation, not proven root cause. No actual endpoint, benchmark or service modification. Cleanup: remove fictional notes if no longer useful.

All outcomes above are illustrative; the learner has not executed the exercise.
