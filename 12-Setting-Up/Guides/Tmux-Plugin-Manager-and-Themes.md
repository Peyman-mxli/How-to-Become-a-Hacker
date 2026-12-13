# TPM, themes and status plugins

[Lesson](../14-The-Multiplexer.md)

TPM is a shell-based manager for tmux plugins. Plugins are executable code with user's privileges. Review provenance, revision and dependencies before installation. A plugin declaration does not install code by itself. Source tree -d .tmux lists directories only; requires tree installed; count is historical. ls or find can inspect actual paths.

## Conditional TPM setup
For an approved disposable environment only, source clones https://github.com/tmux-plugins/tpm to ~/.tmux/plugins/tpm. Check actual config location and existing folder; pin reviewed revision, do not overwrite existing TPM. TPM uses ~/.tmux/plugins or XDG config plugin path depending on setup, configurable via TMUX_PLUGIN_MANAGER_PATH. Keep declarations before initialization; source includes run '~/.tmux/plugins/tpm/tpm' at bottom. run (run-shell alias) executes code on reload. Prefix+I installs declared plugins; prefix+U updates; prefix+Alt+u removes unlisted plugins (review before removal). Current TPM docs confirm capital I. No automatic clone-on-startup needed.

## All source plugins individually
| Repository | Purpose | Setup / first exercise |
|---|---|---|
| [tmux-plugins/tpm](https://github.com/tmux-plugins/tpm) | Manager | Review clone and initialization path; inspect installed plugin list |
| [tmux-plugins/tmux-sensible](https://github.com/tmux-plugins/tmux-sensible) | Opinionated defaults | Declare after TPM, inspect options and overrides in test session |
| [wfxr/tmux-power](https://github.com/wfxr/tmux-power) | Powerline-style theme | Declare selected reviewed revision; inspect status appearance |
| [jimeh/tmux-themepack](https://github.com/jimeh/tmux-themepack) | Collection of themes | Choose one supported theme, inspect upstream option names |
| [dracula/tmux](https://github.com/dracula/tmux) | Dracula theme and optional status modules | Review dependencies, avoid unnecessary external status calls |
| [arcticicestudio/nord-tmux](https://github.com/arcticicestudio/nord-tmux) | Nord palette theme | Review maintained version and compatibility, select theme |
| [catppuccin/tmux](https://github.com/catppuccin/tmux) | Flavors and status styling | Source pins v2.1.3; review release-specific options and installation path |
| [tmux-plugins/tmux-online-status](https://github.com/tmux-plugins/tmux-online-status) | Online/offline indication | Review actual probe endpoint and privacy, no live check here |
| [tmux-plugins/tmux-battery](https://github.com/tmux-plugins/tmux-battery) | Battery status interpolation | Inspect OS dependencies; remote VPS usually has no battery |

Individual maintenance status, releases and dependencies for every theme were not independently audited. Official project links support further study. Do not load all themes simultaneously: they may override status options. Source uses @plugin 'catppuccin/tmux#v2.1.3' and direct run of a different plugin path; use documented release-specific loading order and actual directory. Upstream current examples show a TPM-managed path distinct from the manual XDG clone. Theme options may need to be set before loading. No plugin installed.

## Optional lab F — paper plugin manifest
Select TPM plus exactly one theme and only necessary status plugins. Record repo, reviewed version, directory, expected capabilities, external commands, font, minimum tmux version and rollback. Inspect dependency and code changes before updates. Use manual install on explicit approval instead of automatic bootstrap in .tmux.conf. No network clone or runtime test.

## Optional lab G — interpret indicators
Example fictional status: "online" means configured probe succeeded, not proof of end-to-end service access; battery unavailable may be normal on server; VPN script result requires reviewed actual interface/routing checks, not just a lock symbol. Never display credentials or private endpoints in status. Avoid external commands that run repeatedly or transmit sensitive information.
## References (reviewed December 13, 2026)
- [tmux Getting Started](https://github.com/tmux/tmux/wiki/Getting-Started), [manual](https://man.openbsd.org/tmux)
- [Ghostty configuration](https://ghostty.org/docs/config), [themes](https://ghostty.org/docs/features/theme), [options](https://ghostty.org/docs/config/reference), [Snap package](https://snapcraft.io/ghostty)
- [TPM](https://github.com/tmux-plugins/tpm), [plugin paths](https://github.com/tmux-plugins/tpm/blob/master/docs/changing_plugins_install_dir.md)
- [Catppuccin](https://github.com/catppuccin/tmux), [status line](https://github.com/catppuccin/tmux/blob/main/docs/reference/status-line.md)
