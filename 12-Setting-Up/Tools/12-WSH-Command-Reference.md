# All 27 source-listed wsh commands

[Lesson](../12-The-Terminal-Emulator.md)

This inventory matches the supplied lesson help output, not necessarily the current complete CLI. All examples are unexecuted. Help examples are intentionally used for state-changing, remote or privacy-sensitive commands. Check installed-version help before choosing arguments.

| Command | Purpose | Example / discovery | Caution |
|---|---|---|---|
| ai | Send content to AI block | wsh ai --help | May transmit data; synthetic content only |
| completion | Generate shell completion script | wsh completion --help | Inspect generated script before enabling |
| conn | Manage connection profiles | wsh conn --help | May change remote state |
| deleteblock | Close/delete specified block | wsh deleteblock --help | Save work and confirm target |
| edit | Open file editor | wsh edit note.txt | Scratch file only |
| editconfig | Open Wave configuration | wsh editconfig | Back up settings before edits |
| editor | Edit and wait until editor closes | wsh editor --help | Blocks caller; scratch file only |
| file | Manage files across storage systems | wsh file --help | Check local/remote destination |
| getmeta | Read entity metadata | wsh getmeta --help | May expose context |
| getvar | Read block variables | wsh getvar --help | Do not print secrets |
| help | Display command help | wsh help | Read-only discovery |
| launch | Launch widget by ID | wsh launch --help | Check widget ID |
| notify | Create notification | wsh notify --help | Use synthetic message |
| readfile | Read block file | wsh readfile --help | Avoid private files |
| run | Run command in new block | wsh run --help | Review command and execution context |
| setbg | Set tab background | wsh setbg ~/Pictures/training.jpg | Existing owned image only |
| setconfig | Change configuration key | wsh setconfig --help | Back up settings; no blind edits |
| setmeta | Change entity metadata | wsh setmeta --help | Verify target |
| setvar | Set block variable | wsh setvar --help | Not assumed secret storage |
| ssh | Connect to authorized remote host | wsh ssh --help | Verify host fingerprint |
| term | Open terminal for directory | wsh term --help | Check actual working directory |
| version | Display CLI version | wsh version | Read-only |
| view | Preview/edit file or directory | wsh view . | Use scratch directory |
| wavepath | Display Wave file locations | wsh wavepath --help | Avoid publishing private paths |
| web | Web widget operations | wsh web --help | Review destination and privacy |
| workspace | Manage workspaces | wsh workspace --help | Review target before modifying |
| wsl | Connect to existing WSL distribution | wsh wsl --help | Do not alter distributions |

## Flags
- -b / --block string: select a block ID for commands that support it.
- -h / --help: display help; does not perform normal requested operation.

## Source examples
- sudo snap install --classic waveterm: install with classic confinement on a supported Linux system; review publisher and privileges first.
- waveterm: start installed app.
- wsh view .: directory preview in current Wave context.
- wsh editconfig termthemes.json: open theme configuration, not a generic editor command outside Wave.
- wsh setbg PATH: use actual existing owned image; quote path when needed.

Current references: [wsh](https://docs.waveterm.dev/wsh-reference), [configuration](https://docs.waveterm.dev/config), [keybindings](https://docs.waveterm.dev/keybindings). No commands executed.
