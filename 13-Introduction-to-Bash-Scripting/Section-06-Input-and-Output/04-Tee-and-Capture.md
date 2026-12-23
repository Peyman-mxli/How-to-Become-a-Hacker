# Chapter 4 — tee, capture and text processing
tee copies bytes arriving on stdin to stdout and each file. No -a means truncation; -a append, -- ends options. GNU -p changes handling of pipe output errors, not upstream buffering. A slow producer, buffered command or blocked disk can delay visible output. tee cannot fix a failed upstream command.
```bash
printf '%s\n' 'first' | tee sample.txt
printf '%s\n' 'second' | tee -a sample.txt
data=$(printf '%s\n' 'captured' | tee captured.txt)
printf 'Stored: <%s>\n' "$data"
cat sample.txt captured.txt
```
Expected direct lines first and second, then Stored: <captured>, then first, second, captured from cat. During assignment tee stdout is captured, not displayed; later printf displays it. Trailing newline stripped in variable, file retains it. Use a private temporary directory for this lab. 
Source pipelines: host is DNS client; grep text filters lines; cut -d" " -f4 splits on literal single-space delimiter, which is not the same as arbitrary whitespace; awk '{print $2}' uses awk's field syntax, unlike Bash expansion because program is single quoted. WHOIS output is registry-specific; grep -E 'NetRange|CIDR' matches either term, but textual matches cannot establish authorization. prips expands IPv4 ranges and can create huge lists; source is analyzed only, no lookups or scans. 
Synthetic example: `printf '%s\n' 'demo.invalid has address 192.0.2.10' | grep 'has address' | cut -d ' ' -f4` prints 192.0.2.10 (documentation-only IP). A different spacing or field layout can break it; validate parser assumptions and prefer structured data.
[GNU tee](https://www.gnu.org/software/coreutils/manual/html_node/tee-invocation.html) · [Command substitution](https://www.gnu.org/software/bash/manual/html_node/Command-Substitution.html)
