# NvChad — isolated Neovim configuration

[Lesson](../15-The-Code-Editor.md)

## Architecture
NvChad is a curated configuration for Neovim, not an alternative executable. Its starter loads Lua configuration and a plugin manager; language servers, parsers, formatters and debuggers are separate components. LSP provides language intelligence, Tree-sitter provides syntax trees and DAP integrates debuggers. Dependencies and minimum Neovim version are release-specific: check [installation requirements](https://nvchad.com/docs/quickstart/install/) before choosing a version. A Nerd Font improves icon rendering but is optional for basic editing; configure the terminal font, not the SSH server.

## Source installation versus preservation
The source clones https://github.com/NvChad/starter into ~/.config/nvim. Git clone expects a new or empty destination. Do not delete or overwrite existing Neovim configuration, data, state or cache. Neovim supports NVIM_APPNAME to choose separate directories. This separates configuration namespaces but is not a sandbox: plugins can still access user files and network.

## Optional lab F — isolated installation plan
Only in an approved Linux learning environment, after reviewing official repository and dependencies:
```bash
config_home="${XDG_CONFIG_HOME:-$HOME/.config}"
test ! -e "$config_home/nvim-htb-training"
```
If the test succeeds, confirm the exact path and review a pinned starter revision before cloning into that unused path. Conditional example (not executed):
```bash
git clone https://github.com/NvChad/starter "$config_home/nvim-htb-training"
NVIM_APPNAME=nvim-htb-training nvim
```
First launch may download plugins and execute code. Review lockfile, upstream instructions and plugin dependencies beforehand. Current NvChad docs direct users to follow the release-specific plugin setup and Mason/Tree-sitter installation instructions; do not blindly install every language tool. No installation needed for this lesson. Never launch as root to solve a permission error.

## Optional lab G — themes and navigation
The source uses Space then t then h (sequential leader mapping) to open theme selection. In an already reviewed NvChad install, inspect `:map` and `:checkhealth`; confirm actual leader/mapping. Choose one readable built-in theme; verify syntax colors and contrast. Theme appearance does not guarantee correctness. In plain Neovim, `:colorscheme` reports current theme, and `:colorscheme default` selects built-in default. This does not require NvChad. No actual theme or configuration changed.

## Recovery and troubleshooting
If startup fails, use nvim --clean or ordinary known-good app namespace. Review error messages, Neovim version and dependency requirements. Preserve original configuration and lockfiles; do not remove shared directories blindly. For missing icons inspect terminal font. For missing language features review configured parser/server rather than installing unrelated plugins. No actual runtime tests performed.

[Neovim startup](https://neovim.io/doc/user/starting.html) · [NvChad install](https://nvchad.com/docs/quickstart/install/) · [NvChad themes](https://nvchad.com/themes/)
