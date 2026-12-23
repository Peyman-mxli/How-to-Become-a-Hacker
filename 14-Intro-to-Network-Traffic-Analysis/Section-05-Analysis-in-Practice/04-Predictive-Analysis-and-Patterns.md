# Predictive analysis and behavioral patterns

[Classroom](README.md) | [Core lesson](../05-Analysis-in-Practice.md)

## Baselines and forecasts
Describe typical relationships by asset role, hour and day, not a universal byte threshold. Compare recent observations to representative historical windows; changes in software, maintenance, sensor placement and sampling affect comparison. A prediction requires a stated horizon, uncertainty and validation. Note-taking and summary alone are evidence synthesis, not a predictive model.

## Periodic traffic example
A fictional client connects at 14:00:00, 14:05:00, 14:10:02 and 14:15:01. Inter-arrival gaps are 300, 302, 299 seconds: mean 300.33 seconds. Such regularity merits checking ownership and endpoint process; an update service or health check can produce the same signal. Do not equate periodic traffic with C2. Unknown destination plus new process plus suspicious file evidence raises priority, still requiring corroboration.

## Optional exercise
Run the offline case script in the classroom. Compare the displayed intervals with manual subtraction. Change one timestamp in a disposable dataset copy and observe the difference; check for missing events and overlapping windows. Self-check: what would make a confidence estimate defensible? Representative data, validated method and known error rates. [MITRE ATT&CK T1071](https://attack.mitre.org/techniques/T1071/) · [Zeek connection logs](https://docs.zeek.org/en/current/reference/logs/conn.html)
