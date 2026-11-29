# GNU Screen reference

[Lesson](../06-Basic-Tools.md)

GNU Screen is alternative terminal multiplexer with multiple windows, split regions and detach/reattach. Default Ctrl+A prefix (Tmux Ctrl+B), .screenrc vs .tmux.conf. Check command -v screen and screen --version if installed. Typical local reference screen -S htb-study (named session), screen -ls (list), screen -r htb-study (reattach), Ctrl+A then d (detach). No actual session or installation. If detached session absent check screen -ls; session cannot be expected to survive host reboot. Official https://www.gnu.org/software/screen/manual/screen.html and distro repository. Learn Tmux first, no need to install both. Separate development/log windows for owned projects, protect sensitive terminal output.
