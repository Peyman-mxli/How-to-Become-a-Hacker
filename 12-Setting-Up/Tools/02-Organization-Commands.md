# Section 2 — Organization command reference

[Lesson](../02-Organization.md)

| Command / token | Purpose and interpretation |
|---|---|
| tree .. | Directory hierarchy under parent; may expose private names |
| PS1 | Primary Bash interactive prompt |
| Backslash-u, backslash-h, backslash-w | User, short host, working directory |
| Backslash-D{format} | Dynamically rendered date/time |
| Backslash-dollar | Privilege-sensitive prompt marker |
| Backslash-[ and backslash-] | Mark nonprinting prompt text |
| $(command) | Command substitution; quoting determines evaluation timing |
| date -u +'%Y-%m-%dT%H:%M:%SZ' | UTC timestamp |
| date +%D-%r | Source local month/day/year and 12-hour time |
| script session.log | Record terminal dialogue |
| script -a session.log | Append recording |
| script -c 'echo Training-session' session.log | Record one benign command |
| exit | End recorded child shell |
| command -v script | Check command availability |
| > / >> | Replace / append output |
| 2> | Redirect error output |
| pipe / tee -a file | Pass stdout and duplicate with append |
| umask 077 | Restrict defaults for newly created files |
| mktemp -d | Create unique temporary directory |
| sha256sum file | Compute SHA-256 digest |
| Start-Transcript -Path $log -NoClobber | Record session without overwriting existing file |
| Stop-Transcript | End recording |
| Get-Date -Format o | Round-trip date/time |
| Out-File -Append -LiteralPath $log | Append formatted PowerShell output |
| Tee-Object -FilePath $log | Duplicate output to pipeline and file |
| Get-Content -LiteralPath $log | Read text |
| Get-FileHash -Algorithm SHA256 | Calculate digest |
| Test-Path -LiteralPath $log | Test exact path |
| finally { Stop-Transcript } | End recording after protected block |

All examples unexecuted. Review destination, scope, encoding and stream semantics. Do not record secrets. A log is not a complete audit trail; a hash requires trusted comparison for integrity verification.

## References
Checked December 11, 2026: [Mozilla Sync](https://support.mozilla.org/en-US/kb/sync), [Sync data selection](https://support.mozilla.org/en-US/kb/how-do-i-choose-what-information-sync-firefox), [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), [Proton Pass](https://proton.me/pass), [Proton plans](https://proton.me/pass/pricing), [Start-Transcript 5.1](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.host/start-transcript?view=powershell-5.1), [PowerShell redirection](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_redirection), [Out-File](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/out-file), [util-linux script](https://man7.org/linux/man-pages/man1/script.1.html), [tmux](https://github.com/tmux/tmux/wiki/Getting-Started), [Peek deprecation](https://github.com/phw/peek), [GitHub secret scanning](https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning).
Further reading: [Bash manual](https://www.gnu.org/software/bash/manual/), [GNU coreutils](https://www.gnu.org/software/coreutils/manual/). Direct retrieval of the Bash prompt and GNU tee HTML subsections failed; general syntax explanations are not independent tests of those pages.
