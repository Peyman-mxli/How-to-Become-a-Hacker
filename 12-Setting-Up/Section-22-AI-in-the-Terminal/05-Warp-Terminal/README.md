# Warp Terminal
Cross-platform terminal with command blocks, AI assistance, debugging and collaboration. AI may suggest commands; inspect each before execution. Example ls -al combines -a (hidden entries) and -l (long listing) in Unix shell. PowerShell equivalent is Get-ChildItem -Force, with different formatting.

## Conditional installation
Download correct OS/architecture package from https://www.warp.dev/ and verify source. Linux Debian-family: cd ~/Downloads; ls -lh warp-terminal*.deb; dpkg-deb -I ./ACTUAL_FILENAME.deb; sudo apt install ./ACTUAL_FILENAME.deb; warp-terminal. Replace filename; source April 2025 package is historical. dpkg-deb -I reads metadata, not authenticity. apt ./ installs local package plus dependencies. Native Windows/macOS use official installers. Check app version and settings; do not change default shell automatically.

## AI and pricing
Source Enterprise-only statement is historical. Current docs distinguish personal provider API keys, custom inference endpoints and enterprise managed cloud routing. Check current plan eligibility and charges; a custom endpoint does not prove localhost works or requests remain offline. Do not buy a plan for this lesson. Use Wave/Python as free-first local alternative. Review privacy controls and avoid sharing terminal logs with secrets. No installation, subscription or AI request performed.
References https://docs.warp.dev/agents/inference/custom-inference-endpoint/ ; https://docs.warp.dev/agents/inference/bring-your-own-api-key/ ; https://docs.warp.dev/enterprise/enterprise-features/bring-your-own-llm/
