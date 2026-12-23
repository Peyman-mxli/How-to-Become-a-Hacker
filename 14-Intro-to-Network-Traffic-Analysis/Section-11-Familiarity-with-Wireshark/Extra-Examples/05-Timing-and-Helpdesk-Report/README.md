# Fictional timing analysis and evidence-based report

[Examples index](../README.md)

```bash
python3 analyze_timeline.py training_timeline.csv
```
Expected baseline largest measured stage request-to-first-response 60 ms; DNS-delay case 900 ms DNS; connect-delay 1000 ms TCP; response-delay 1200 ms application response interval; local HTTP 4 ms request-response, synthetic DNS zero placeholder (not measured DNS); incomplete connection no first response. Compare phases while recognizing gaps, overlap and missing observations. Build report with observed stage, hypothesis, potential alternatives and next verification step. For a real capture, use timestamps and correlated packets; browser DevTools provides additional authorized navigation timing. Never declare root cause based on largest interval alone.
