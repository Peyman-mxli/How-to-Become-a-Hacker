# Measure fictional coverage and observation status

[Examples](../README.md)

Use [the CSV fixture](../../Tools/scenarios.csv) locally. The planned six rows include four observations: three match, one mismatches; two are unmeasured. Manually calculate 4/6 = 66.67% planned-case coverage and 3/4 = 75% observed match rate. Compare with [the analyzer](../../Tools/Scenario-Analyzer.py) or open the interactive classroom. **Expected:** all six knowledge/perspective combinations represented once; unmeasured cases remain open. **Troubleshooting:** malformed data should fail rather than silently count a case. **Cleanup:** no data changes or network activity; remove only disposable local copies.
