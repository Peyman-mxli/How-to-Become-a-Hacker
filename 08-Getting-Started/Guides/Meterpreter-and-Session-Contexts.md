# Meterpreter and session contexts

[Lesson](../09-Public-Exploits.md)

Meterpreter is a Metasploit payload/session environment distinct from framework console and native OS shell. Source demonstrates getuid (session identity), shell (native shell), whoami (shell identity), result NT AUTHORITY\SYSTEM (highly privileged LocalSystem account, not ordinary administrator). Prompts msf6 >, meterpreter >, C:\>, $ illustrate contexts. Conceptual only, no session created by assistant. Like earlier SMBClient vs Bash distinction, know command interpreter before typing. Source mentions post-exploitation and pivoting functions; do not expand scope, persist, collect unrelated data or assume access authorization. Historical practice machines Granny, Grandpa, Jerry, Blue, Lame, Optimum, Legacy, Devel; future Nibbles walkthrough. Official https://docs.metasploit.com/ ; https://academy.hackthebox.com/.
