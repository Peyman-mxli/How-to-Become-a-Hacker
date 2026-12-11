# Cross-Platform Logging and Evidence

[Lesson](../02-Organization.md)

## Prerequisites and scope

Owned Windows or Linux/WSL system, existing shell and utilities, no administrator rights or network activity. Use only synthetic nonsecret text. All results below are illustrative; no exercises executed by the learner in this section.

## Time and prompt

Use UTC and date-first names with zero-padded fields, e.g. 20261211T154600Z-training.log. Record actual clock and timezone, and known offsets. A prompt timestamp is display time, not exact command duration. In an interactive Bash shell, enter each line separately to see the prompt change and restore it:

```bash
old_ps1=$PS1
PS1='[\D{%Y-%m-%d %H:%M:%S}] \u@\h:\w\$ '
PS1=$old_ps1
unset old_ps1
```

Save original value; assign quoted prompt; restore; unset temporary variable. No .bashrc change. Original VPN helper scripts are unavailable. ANSI and octal sequences affect rendering; nonprinting markers keep cursor positioning correct.

## Optional lab C — Linux evidence

Check availability with command -v for mktemp, date, printf, tee, script, cat and sha256sum. Run in Bash on an owned system. Subshell limits changes to current directory and umask. Stop on errors.

```bash
(
  umask 077
  root=$(mktemp -d) || exit 1
  cd -- "$root" || exit 1
  printf 'Workspace: %s\n' "$root"
  date -u +'%Y-%m-%dT%H:%M:%SZ' > results.log
  printf '%s\n' 'Illustrative result A' >> results.log
  printf '%s\n' 'Illustrative result B' | tee -a results.log
  cat results.log
  sha256sum results.log
  script -c 'echo Training-session' session.log
  cat session.log
  ls -la
)
```

Parentheses create a subshell; umask 077 limits new group/other permissions; mktemp -d creates unique directory; || exits on failure; cd -- prevents option parsing; quotes preserve spaces. Date formats time; > writes initial file; >> appends; printf %s formats a string and newline; tee -a duplicates and appends; cat reads; sha256sum computes digest; script -c records a specified harmless command; ls -la shows all entries. Expected results.log contains timestamp and two sample lines; terminal output shows second line, readback and digest. session.log contains Training-session with possible metadata/control bytes. If script is unavailable, record limitation and omit step. No input logging.

Inspect the printed temporary path and inventory; only if the expected files exist, remove those exact files and then the empty directory with rmdir. No recursive cleanup; stop on unexpected contents. Never copy an unrelated path.

## Optional lab D — PowerShell evidence

Fresh session, no secret inputs. Use unique temporary directory.

```powershell
$root = Join-Path ([IO.Path]::GetTempPath()) ("Setup-S02-" + [guid]::NewGuid().ToString("N"))
if (Test-Path -LiteralPath $root) { throw "Unexpected existing path" }
New-Item -ItemType Directory -Path $root -ErrorAction Stop
$log = Join-Path $root "session.log"
$result = Join-Path $root "results.log"
Start-Transcript -Path $log -NoClobber -ErrorAction Stop
try {
    Get-Date -Format o
    "Illustrative result A" > $result
    "Illustrative result B" | Out-File -LiteralPath $result -Append
    Get-Content -LiteralPath $result
} finally {
    Stop-Transcript
}
Get-Item -LiteralPath $log,$result | Select-Object Name,Length
Get-FileHash -LiteralPath $log,$result -Algorithm SHA256
Get-ChildItem -LiteralPath $root -Force
```

Join-Path combines path components; GUID reduces collisions; Test-Path checks existing directory; throw stops continuation; New-Item creates directory; -ErrorAction Stop turns relevant errors into terminating errors; -NoClobber prevents overwrite; finally attempts to stop transcription even if protected commands fail. Get-Date -Format o displays round-trip time; > replaces file; Out-File -Append adds formatted output; Get-Content reads; Get-Item and Get-FileHash validate existence and fingerprint. Expected two lines in results.log; transcript contains host/session information, so never publish it unreviewed. Exact length and hash vary.

After verifying only the two expected files are present:

```powershell
Remove-Item -LiteralPath $log,$result -ErrorAction Stop
Remove-Item -LiteralPath $root -ErrorAction Stop
Test-Path -LiteralPath $root
```

Expected False. Stop if unexpected files exist. No recursive deletion.

## Streams and limitations

| Operator | Bash | PowerShell |
|---|---|---|
| > | stdout replace | success stream replace |
| >> | stdout append | success stream append |
| 2> | stderr redirect | error stream redirect |
| 2>&1 | stderr to current stdout destination | error into success stream |
| pipe | stdout to next command | objects between cmdlets |
| tee / Tee-Object | duplicate output | duplicate pipeline output to file or variable |

Native commands and PowerShell versions differ; PowerShell 7.4 changed native stdout redirection, and file encodings differ between editions. Formatted text is not lossless object serialization. Use structured CSV/JSON for object fields. Bash pipeline exit status is normally the last command; consider pipefail when appropriate. Recording may capture sensitive metadata and text, but can omit some activity. Avoid util-linux input logging; it records even non-echoed input. Logs and hashes alone do not prove non-involvement in an incident.

## Evidence screenshots

Capture approved results, record timestamp, method and scope, protect original, record digest and prepare reviewed sanitized derivatives. Keep secrets out of logs and screenshots. Flameshot is source-listed; Peek is deprecated. tmux is a multiplexer with explicit logging configuration; Ghostty is an emulator, features not tested.

## Review

1. Which operator appends? >> or tee -a / Out-File -Append.
2. Does Start-Transcript capture every action? No, only relevant session activity, subject to host limitations.
3. Can input recording capture passwords? Yes, including non-echoed inputs.
4. Why date-first UTC names? Sorting and timezone clarity.
5. Does a digest establish provenance? No; compare to a trusted reference and preserve contextual evidence.

## References
Checked December 11, 2026: [Mozilla Sync](https://support.mozilla.org/en-US/kb/sync), [Sync data selection](https://support.mozilla.org/en-US/kb/how-do-i-choose-what-information-sync-firefox), [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), [Proton Pass](https://proton.me/pass), [Proton plans](https://proton.me/pass/pricing), [Start-Transcript 5.1](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.host/start-transcript?view=powershell-5.1), [PowerShell redirection](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_redirection), [Out-File](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/out-file), [util-linux script](https://man7.org/linux/man-pages/man1/script.1.html), [tmux](https://github.com/tmux/tmux/wiki/Getting-Started), [Peek deprecation](https://github.com/phw/peek), [GitHub secret scanning](https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning).
Further reading: [Bash manual](https://www.gnu.org/software/bash/manual/), [GNU coreutils](https://www.gnu.org/software/coreutils/manual/). Direct retrieval of the Bash prompt and GNU tee HTML subsections failed; general syntax explanations are not independent tests of those pages.
