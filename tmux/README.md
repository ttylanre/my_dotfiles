# Tmux Configuration

A Catppuccin Mocha `tmux` setup (requires `tmux >= 3.3` for `popup-border-lines`; `tmux 3.8+` for native floating panes) built for both Linux desktop (Wayland/Niri) and Android/Termux.

---

## Prerequisites

1. **Nerd Font** (e.g., *JetBrainsMono Nerd Font*) in your terminal for status pills and Nerd Font glyphs.
2. **TPM (Tmux Plugin Manager)** — included as a git submodule at `tmux/.tmux/plugins/tpm` (auto-clones on first launch if missing).
3. **CLI tools:**
   - `fzf` and `zoxide` (for `tmux-sessionx`, `tmux-worktree`, `tmux-sessionizer`, and branch checkout)
   - `eza` (directory tree preview in `tmux-sessionx`)
   - `lazygit` and `btop` (optional popups)
   - Clipboard: `wl-copy` / `xclip` on Linux, or `termux-clipboard-set` (Termux:API) on Termux

---

## Installation

From the dotfiles repo root:

```bash
git submodule update --init --recursive
stow tmux bin
```

Launch `tmux` and press `C-a I` to install plugins via TPM, then `C-a r` to reload.

---

## Architecture & Key Features

- **Custom Prefix (`C-a`):** Bound via `prefix None` + `switch-client -T prefix \; refresh-client` so the border and status pill turn peach (`#fab387`) immediately when prefix is pending (`C-a Esc` cancels immediately; `C-a C-a` sends literal `C-a`).
- **Modal Workspace Layer (`Prefix + Space`):** Enters the `workspace` key table (mauve `#cba6f7` border/pill) for repeatable pane/window/layout actions without re-pressing the prefix. Press `?` inside workspace mode for the cheat sheet ([workspace-keys.txt](.config/tmux/workspace-keys.txt)), or `q` / `Esc` / mouse click to exit.
- **Native Floating Panes & Popups:** Centered floats (`Prefix + *`, toggle tile/float with `Prefix + @`), `lazygit` (`Prefix + G`), `btop` (`Prefix + B`), and a toggleable `scratchpad` popup (`Prefix + \`, filtered out of `sessionx`).
- **Nested Tmux Passthrough (`F12`):** Switches to key-table `off` and dims the status bar so keys pass through to an inner/remote `tmux` session; press `F12` again to restore.
- **Cross-Platform Clipboard & Status:**
  - `tmux-yank` uses `wl-copy`/`xclip` on Linux and falls back to `termux-clipboard-set` via `@custom_copy_command` on Termux, keeping selections highlighted (`copy-pipe-no-clear`).
  - [tmux-status](.config/tmux/tmux-status) renders git status (`--no-optional-locks`, stash count, rebase/merge state) plus CPU/RAM on desktop or a compact time-only pill (`HH:MM`) on Termux / narrow terminals (`< 110` columns).
  - [tmux-notify](.config/tmux/tmux-notify) sends desktop notifications via `notify-send` on `alert-bell` and per-window `alert-silence` (`Prefix + _`).
- **Session Persistence:** `tmux-resurrect` + `tmux-continuum` auto-save every 15 minutes and restore on startup (with `nvim` session strategy).

---

## Quick Reference

### General & Prefix (`C-a`)
| Key | Action |
| :--- | :--- |
| `C-a C-a` | Send literal `C-a` |
| `C-a Esc` | Cancel prefix mode |
| `C-a Space` | Enter **workspace mode** |
| `C-a r` / `C-a e` | Reload config / edit & reload config |
| `C-a s` | `tmux-sessionx` fuzzy session switcher |
| `C-a \|` / `C-a -` / `C-a c` | Split horizontal / vertical / new window (keeps cwd) |
| `C-a n` / `C-a p` / `S-Left` / `S-Right` | Next / prev / reorder window |
| `C-h/j/k/l` / `C-\` | Navigate panes & Neovim splits (`vim-tmux-navigator`) |
| `C-a *` / `C-a @` / `C-a J` | New float / toggle float↔tiled / join pane |
| `C-a G` / `C-a B` / `C-a \` | Popups: `lazygit` / `btop` / `scratchpad` |
| `C-a _` / `C-a S` | Toggle 30s silence monitor / sync panes |
| `C-a R` / `C-a K` | Respawn dead pane / clear scrollback history |
| `F12` | Toggle passthrough mode (`off` key table) |

### Copy Mode (`Prefix + [`)
| Key | Action |
| :--- | :--- |
| `v` / `C-v` | Begin selection / rectangle toggle |
| `y` / Mouse drag | Copy to system clipboard without clearing selection |
| `L` | Toggle hybrid line numbers |
| `M-k` / `M-j` | Previous / next shell prompt |
| `Esc` | Clear selection (or exit copy mode if none) |

### Companion Scripts (`bin/.local/bin/`)
- `tmux-sessionizer` — Fuzzy-switch or create project & `.worktrees/` sessions (`editor` + `shell` windows).
- `tmux-worktree` — Create, switch, or remove `git worktree` checkouts and their paired `<project>(<branch>)` tmux sessions (`Prefix + Space, w`).
- `foot-tmux` — `fuzzel`-based Niri window/client & tmux pane switcher.
