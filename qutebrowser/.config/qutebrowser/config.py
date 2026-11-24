# ~/.config/qutebrowser/config.py
# Ricing config: Catppuccin Mocha, glass transparency, vertical tabs, nvim everything.
import os

config.load_autoconfig()  # keep anything you set with :set

HOME = os.path.expanduser('~')
CFG = f'{HOME}/.config/qutebrowser'

# ───────────────────────── Toggles ─────────────────────────
TRANSPARENT = True        # glass chrome (needs full restart to change)
TRANSPARENT_PAGES = False  # force see-through web pages (breaks some sites)
TERMINAL = 'kitty'        # used for Ctrl+e -> nvim

# ───────────────────────── Theme ─────────────────────────
try:
    import catppuccin
    catppuccin.setup(c, 'mocha', True)
except ImportError:
    pass  # theme repo missing: clone catppuccin/qutebrowser into ~/.config/qutebrowser/catppuccin

FONT = 'JetBrainsMono Nerd Font'
c.fonts.default_family = FONT
c.fonts.default_size = '11pt'
c.fonts.hints = f'bold 11pt {FONT}'

# ───────────────────────── Behavior ─────────────────────────
c.url.searchengines = {
    'DEFAULT': 'https://duckduckgo.com/?q={}',
    'g':   'https://www.google.com/search?q={}',
    'aw':  'https://wiki.archlinux.org/index.php?search={}',
    'gh':  'https://github.com/search?q={}',
    'yt':  'https://www.youtube.com/results?search_query={}',
    'nix': 'https://search.nixos.org/packages?query={}',
}
c.url.start_pages = [f'file://{CFG}/start.html']
c.url.default_page = f'file://{CFG}/start.html'

c.input.insert_mode.auto_enter = True
c.input.insert_mode.auto_leave = True
c.scrolling.smooth = True
c.scrolling.bar = 'never'
c.content.blocking.method = 'both'   # needs: sudo pacman -S python-adblock
c.content.autoplay = False
c.content.notifications.enabled = True
c.downloads.position = 'bottom'
c.downloads.remove_finished = 5000
c.completion.shrink = True
c.completion.height = '40%'
c.completion.scrollbar.width = 0
c.completion.use_best_match = True
c.auto_save.session = True           # restore tabs on restart

# ───────────────────────── Tabs ─────────────────────────
c.tabs.position = 'left'
c.tabs.width = '16%'
c.tabs.show = 'always'
c.tabs.padding = {'top': 5, 'bottom': 5, 'left': 9, 'right': 9}
c.tabs.indicator.width = 0
c.tabs.favicons.scale = 1.0
c.tabs.title.format = '{audio}{index}: {current_title}'
c.tabs.title.format_pinned = '{index}'
c.tabs.last_close = 'close'

# ───────────────────────── Statusbar ─────────────────────────
c.statusbar.widgets = ['keypress', 'url', 'scroll', 'history', 'progress']
c.statusbar.show = 'always'
c.statusbar.padding = {'top': 4, 'bottom': 4, 'left': 8, 'right': 8}

# ───────────────────────── Hints ─────────────────────────
c.hints.chars = 'asdfghjkl'
c.hints.uppercase = True
c.hints.radius = 4
c.hints.padding = {'top': 2, 'bottom': 2, 'left': 5, 'right': 5}

# ───────────────────────── Window ─────────────────────────
c.window.title_format = '{perc}{current_title}'
c.window.hide_decoration = True      # nice on tiling WMs

# ───────────────────────── Dark mode ─────────────────────────
c.colors.webpage.preferred_color_scheme = 'dark'
# Inverting pages fights with transparent backgrounds, so only use it when opaque
c.colors.webpage.darkmode.enabled = not TRANSPARENT_PAGES
c.colors.webpage.darkmode.policy.images = 'smart'

# ───────────────────────── Glass transparency ─────────────────────────
if TRANSPARENT:
    c.window.transparent = True

    def rgba(r, g, b, a):
        return f'rgba({r}, {g}, {b}, {a})'

    base    = rgba(30, 30, 46, 140)
    mantle  = rgba(24, 24, 37, 110)
    surface = rgba(49, 50, 68, 170)
    mauve   = rgba(203, 166, 247, 200)
    clear   = 'transparent'

    # Tabs
    c.colors.tabs.bar.bg = clear
    c.colors.tabs.odd.bg = clear
    c.colors.tabs.even.bg = clear
    c.colors.tabs.odd.fg = '#a6adc8'
    c.colors.tabs.even.fg = '#a6adc8'
    c.colors.tabs.selected.odd.bg = surface
    c.colors.tabs.selected.even.bg = surface
    c.colors.tabs.selected.odd.fg = mauve
    c.colors.tabs.selected.even.fg = mauve
    c.colors.tabs.pinned.odd.bg = clear
    c.colors.tabs.pinned.even.bg = clear
    c.colors.tabs.pinned.selected.odd.bg = surface
    c.colors.tabs.pinned.selected.even.bg = surface

    # Statusbar
    c.colors.statusbar.normal.bg = mantle
    c.colors.statusbar.command.bg = mantle
    c.colors.statusbar.insert.bg = rgba(166, 227, 161, 120)
    c.colors.statusbar.passthrough.bg = rgba(137, 180, 250, 120)
    c.colors.statusbar.url.success.https.fg = '#a6e3a1'

    # Completion
    c.colors.completion.even.bg = base
    c.colors.completion.odd.bg = base
    c.colors.completion.category.bg = mantle
    c.colors.completion.item.selected.bg = surface
    c.colors.completion.item.selected.fg = mauve
    c.colors.completion.item.selected.match.fg = '#f38ba8'
    c.colors.completion.scrollbar.bg = clear

    # Hints stay solid for readability
    c.colors.hints.bg = mauve
    c.colors.hints.fg = '#11111b'

    # Messages / prompts
    c.colors.messages.info.bg = base
    c.colors.prompts.bg = base

    if TRANSPARENT_PAGES:
        c.colors.webpage.bg = 'transparent'
        c.content.user_stylesheets = [f'{CFG}/transparent.css']

# ───────────────────────── Editor: nvim ─────────────────────────
c.editor.command = [TERMINAL, 'nvim', '{file}', '-c', 'normal {line}G{column0}l']

# ───────────────────────── Keybinds ─────────────────────────
# Hide / show chrome
config.bind('xb', 'config-cycle statusbar.show always never')
config.bind('xt', 'config-cycle tabs.show always never')
config.bind('xl', 'config-cycle tabs.position top left')
config.bind('xx', 'config-cycle statusbar.show always never ;; config-cycle tabs.show always never')

# Command-line navigation
config.bind('<Ctrl-j>', 'completion-item-focus next', mode='command')
config.bind('<Ctrl-k>', 'completion-item-focus prev', mode='command')

# Reload config
config.bind('<Space>r', 'config-source ;; message-info "config reloaded"')
config.bind('<Space>e', 'config-edit')

# Tabs, vim-ish
config.bind('<Ctrl-h>', 'tab-prev')
config.bind('<Ctrl-l>', 'tab-next')
config.bind('<Alt-h>', 'tab-move -')
config.bind('<Alt-l>', 'tab-move +')
config.bind('<Space>p', 'cmd-set-text -s :tab-select')   # fuzzy tab switcher
config.bind('<Space>d', 'tab-close')

# Quality of life
config.bind('<Space>m', 'spawn mpv {url}')               # play video in mpv
config.bind('<Space>M', 'hint links spawn mpv {hint-url}')
config.bind('<Space>y', 'yank title')
config.bind('<Space>t', 'config-cycle colors.webpage.darkmode.enabled')
config.bind('<Space>o', 'cmd-set-text -s :open -t')
# Press 'ca' to grant clipboard access for 15 seconds on the current page
config.bind('ca', 'set -t content.javascript.clipboard access ;; cmd-later 15s set -p content.javascript.clipboard none')
