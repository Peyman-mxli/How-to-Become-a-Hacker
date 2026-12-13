# Tmux configuration — annotated source analysis

[Lesson](../14-The-Multiplexer.md)

The supplied configuration is an example, not a validated deployment. This reference explains each distinct directive or repeated pattern; no source configuration executed. Read the installed tmux manual and plugin version documentation.

## Core settings and shortcuts
| Directive / pattern | Meaning |
|---|---|
| unbind r | Remove existing prefix+r binding |
| bind r source-file ~/.tmux.conf ; display ... | Reload config then show message; in actual config escape separator as \; |
| set -g prefix C-space | Global session prefix Ctrl+Space; default Ctrl+b no longer primary |
| set -g mouse on | Enable mouse selection, resize and supported scrolling; repeated line redundant |
| set-option -g history-limit 50000 | Scrollback lines for newly created windows/panes; memory/privacy implications |
| set -g base-index 1 | Start window numbering at 1 |
| setw -g pane-base-index 1 | Start pane numbering at 1 |
| set-option -g automatic-rename on | Enable automatic window naming |
| automatic-rename-format '#{b:pane_current_path}' | Use basename of active pane path |
| unbind W | Remove prior capital W binding |
| bind-key W command-prompt ... new-window -n '%%' | Prompt for window name, create named window; review unusual input quoting |
| bind-key t command-prompt ... rename-window '%%' | Prompt and rename active window; replaces default binding |
| bind-key 0 through 9 select-window -t N | Select existing window by numeric index; 0 may not exist |
| bind-key P command-prompt ... select-pane -T '%%' | Set pane title |
| bind x split-window -v | Create top/bottom panes |
| bind y split-window -h | Create left/right panes |
| bind-key h/j/k/l select-pane -L/-D/-U/-R | Move left/down/up/right |

set and set-option are aliases; setw targets window options; -g global, -w window, -a append, -F expand formats when setting. bind and bind-key are aliases. Prefix keys are not shell commands. Reloading can execute commands; avoid loading unknown config.

## Plugins, color variables and terminal capabilities
@plugin declarations are interpreted by TPM. Source declares tpm, catppuccin/tmux#v2.1.3, tmux-online-status and tmux-battery; earlier example also uses tmux-sensible. #v2.1.3 selects source release reference, not necessarily current. The explicit run path must match the chosen installation method. Do not load same theme twice or combine unrelated plugin directories. run is alias of run-shell; it executes external code. default-terminal "tmux-256color" requires corresponding terminfo on hosts consuming that TERM; check infocmp tmux-256color. True-color support also depends on terminal features. Never set TERM arbitrarily to force color.

@catppuccin_flavor "mocha" selects flavor, @catppuccin_window_status_style "rounded" selects style if supported by pinned plugin version. Set release-specific options at appropriate initialization point. Source defines these custom user options:
| Group | Names and intended roles |
|---|---|
| Warm accents | @rosewater, @flamingo, @pink, @mauve, @red, @maroon, @peach, @yellow |
| Cool accents | @green, @teal, @sky, @sapphire, @blue, @lavender |
| Foreground hierarchy | @text, @subtext1, @subtext0 |
| Neutral layers | @overlay2, @overlay1, @overlay0, @surface2, @surface1, @surface0 |
| Background layers | @base, @mantle, @crust, @thm_bg |

Every @ option is a user-defined variable, not automatically a Catppuccin internal setting. The source's actual custom RGB values are not reproduced here; use your own palette. @online_icon "ok" and @offline_icon "nok" configure plugin result strings; inspect actual installed plugin. Font glyphs need supported client font; no font redistribution.

## Status bar, format syntax and source fragments
| Source pattern | Interpretation / caveat |
|---|---|
| status-position bottom | Place status bar below panes |
| status-style bg=#{@thm_bg},fg=#{@text} | Set fixed background/text style; not true transparency |
| status-left-length / status-right-length 100 | Maximum character lengths, not guaranteed widths |
| status-left "" / status-right "" | Initialize empty strings |
| set -ga status-left/right ... | Append fragments in order |
| #{?client_prefix,YES,NO} | Conditional on active prefix state |
| #[bg=...,fg=...,bold] | Inline style sequence |
| #S | Session name |
| #{pane_current_command} | Current pane command |
| #{b:pane_current_path} | Basename of current pane path |
| #{s|$USER|~|:...} | Regex substitution; shell expansion and basename limit intended home abbreviation |
| #{=/-32/...:...} | Format truncation with ellipsis, negative width retains end |
| #{?window_zoomed_flag,...,} | Display zoom marker only when zoomed |
| #{e|>=:10,#{battery_percentage}} | Numeric comparison 10 >= reported battery percentage; plugin interpolation order and percent suffix can affect result |
| #{battery_icon} / #{battery_percentage} | Plugin-generated battery values |
| #{==:#{online_status},ok} | Compare plugin output to configured string |
| #(~/vpn_status.sh) | Execute external script for status output; not supplied, omit until reviewed |
| %Y-%m-%d / %H:%M | Date/time formatting on tmux host |
| #I / #W | Window index / name |
| window-status-format | Inactive tab format |
| window-status-current-format | Active tab format |
| window-status-style | Base tab style |
| window-status-last-style | Last selected window style |
| window-status-activity-style | Activity notification style |
| window-status-bell-style | Bell notification style |
| window-status-separator | Separator between window entries |
| pane-border-status off | Hide pane border title/status |
| pane-active-border-style | Highlight active pane border |
| pane-border-style | Style inactive borders |
| pane-border-lines single | Single-line border glyph style; check version |
| set -wg automatic-rename on | Enable global window automatic rename |
| automatic-rename-format "Window" | Later value overrides earlier basename intent where effective |
| status-justify absolute-centre | Center window list relative to whole status line |
| status-format[1] "" | Empty second row format; needs status row count >= 2 |
| if "test ! -d ..." "run 'git clone ... && ...'" | Conditional bootstrap downloads/executes code during reload; avoid automatic unreviewed install |
| run '~/.tmux/plugins/tpm/tpm' | Initialize reviewed TPM at actual installed path |

Format strings have their own escaping, conditional and nesting semantics. Shell variables and external commands can expose private metadata; keep sensitive information out of status output. Online status and VPN lock are not authoritative security evidence.

## Optional lab H — original dependency-free status bar
Use the isolated socket lab in the session guide, and add these lines to its scratch configuration before starting:
```tmux
set -g status on
set -g status-position bottom
set -g status-style 'bg=#172333,fg=#dce3ed'
set -g status-left '#S | '
set -g status-right '%Y-%m-%d %H:%M'
set -g window-status-current-format '[#I:#W]'
set -g pane-active-border-style 'fg=#85ce9a'
```
No plugin, external script or special font required. Inspect with tmux -S SOCKET show-options -g (replace SOCKET with exact scratch socket path); source-file of a reviewed scratch config reloads only that test server. No general-purpose config syntax checker guarantees runtime safety; check errors and behavior on isolated server. Preserve original config and terminate only disposable session. No test executed on learner system.

[tmux manual](https://man.openbsd.org/tmux) · [Getting Started](https://github.com/tmux/tmux/wiki/Getting-Started) · [Catppuccin status line](https://github.com/catppuccin/tmux/blob/main/docs/reference/status-line.md)
