# TTY and PTY reference

TTY is a terminal interface; PTY is a master/slave pseudoterminal pair providing terminal semantics to software. A plain socket stream does not provide terminal line discipline, signal handling, job control or window size. Python's pty module exposes pseudoterminal functionality; stty reads/changes terminal settings. Ctrl+Z typically suspends a foreground job, fg resumes it. Raw mode changes character processing, -echo suppresses echo. TERM advertises terminal capabilities, not geometry. Course sample xterm-256color, 67 rows and 318 columns is illustrative.

Local WSL inspection (read-only): `tty`, `stty -a`, `stty size`, `printf '%s\\n' "$TERM"`. The size is rows then columns; values change when resizing the terminal. If local settings are accidentally disturbed, `stty sane` or `reset` may restore usability. A PTY does not confer permissions or authenticated transport.

References: https://man7.org/linux/man-pages/man7/pty.7.html ; https://docs.python.org/3/library/pty.html ; https://www.gnu.org/software/coreutils/manual/html_node/stty-invocation.html
