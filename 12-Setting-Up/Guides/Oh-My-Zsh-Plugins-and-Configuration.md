# Oh My Zsh — framework and both external plugins

[Lesson](../13-The-Shell.md)

## Framework
Oh My Zsh loads shell configuration, aliases, completions, plugins and theme. It is not a shell or terminal emulator. Framework and plugins execute with current user's privileges. Source installer runs sh -c "$(curl -fsSL URL)" directly: curl downloads, -f handles HTTP failure, -s quiets progress, -S shows errors, -L follows redirects, command substitution inserts script text and sh -c executes it. Review official script before running. Source prompts to change default shell and creates backup .zshrc.pre-oh-my-zsh; backup existence is not a full rollback strategy.

## Optional lab C — installer review only
```bash
root=$(mktemp -d) || exit 1
curl -fL --output "$root/install.sh" https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh
less "$root/install.sh" 
```

Use only trusted network/source; command downloads but does not execute. Pin reviewed commit for repeatability. In a disposable approved environment only, official installer supports sh PATH --unattended --keep-zshrc to avoid chsh/start and preserve existing .zshrc. This still installs code and is not executed in this lab. Do not assume flags remove all side effects; inspect actual script and version.

## Plugin 1 — zsh-autosuggestions
Suggests text in command buffer based on history by default; completion strategy optional. Accept with configured widget (often right arrow at end of buffer); review text before pressing Enter. It does not automatically execute. History can contain sensitive material; never type secrets as CLI arguments merely because a suggestion is convenient.
## Plugin 2 — zsh-syntax-highlighting
Highlights command line based on parsing and shell context. Color may indicate recognized commands, quotes or operators; not a malware detector or guarantee of successful execution. Upstream says it must be last sourced. If using framework, load last in list and ensure no later editing-widget setup conflicts.

## Conditional installation — only disposable Oh My Zsh environment
```bash
custom="${ZSH_CUSTOM:-$HOME/.oh-my-zsh/custom}"
git clone https://github.com/zsh-users/zsh-autosuggestions "$custom/plugins/zsh-autosuggestions"
git clone https://github.com/zsh-users/zsh-syntax-highlighting.git "$custom/plugins/zsh-syntax-highlighting"
```

Check destination does not exist before each clone; review repo and pin reviewed revision, never overwrite an existing plugin. Git clone creates local repository; .git suffix optional for these GitHub URLs. Quoting protects spaces; :- substitutes default for unset/empty parameter. Set existing plugins array once before source "$ZSH/oh-my-zsh.sh":
```bash
plugins=(git zsh-autosuggestions zsh-syntax-highlighting)
```

Merge other necessary entries and keep highlighting last. git is example built-in plugin. Validate config and open separate shell, do not blindly replace .zshrc or source untrusted files.
## Optional lab D — configuration review
Inspect fictional array with duplicates and highlight loaded first. Rewrite as single list with unique names, highlighting last. Explain which plugin supplies suggestion versus color. Test a synthetic command such as printf in an already configured disposable shell; inspect suggestion without executing, then clear buffer. Do not deliberately run invalid/unsafe commands. No plugins actually installed.
## Troubleshooting
Plugin not found: check custom path and exact directory names; suggestions missing: inspect active keybindings/history; colors incorrect: check sourcing order and installed version. Slow startup: disable one optional plugin in a backed-up scratch configuration, measure, restore. Never automatically update unreviewed code across servers.
## Official references — reviewed December 13, 2026
- [Zsh startup files](https://zsh.sourceforge.io/Doc/Release/Files.html), [completion](https://zsh.sourceforge.io/Doc/Release/Completion-System.html), [new-user setup](https://zsh.sourceforge.io/Doc/Release/User-Contributions.html)
- [Oh My Zsh](https://github.com/ohmyzsh/ohmyzsh), [installer](https://github.com/ohmyzsh/ohmyzsh/blob/master/tools/install.sh), [plugin overview](https://github.com/ohmyzsh/ohmyzsh/wiki/Plugins-Overview)
- [Autosuggestions installation](https://github.com/zsh-users/zsh-autosuggestions/blob/master/INSTALL.md), [syntax highlighting installation](https://github.com/zsh-users/zsh-syntax-highlighting/blob/master/INSTALL.md)
- [Powerlevel10k](https://github.com/romkatv/powerlevel10k), [font documentation](https://github.com/romkatv/powerlevel10k/blob/master/font.md)
