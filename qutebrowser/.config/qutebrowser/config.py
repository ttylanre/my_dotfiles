# ~/.config/qutebrowser/config.py
# Ricing config: Catppuccin Mocha, glass transparency, vertical tabs, nvim everything.
import os

config.load_autoconfig()  # keep anything you set with :set

HOME = os.path.expanduser('~')
CFG = f'{HOME}/.config/qutebrowser'

# ───────────────────────── Toggles ─────────────────────────
TRANSPARENT = True        # glass chrome (needs full restart to change)
TRANSPARENT_PAGES = False  # force see-through web pages (breaks some sites)
TERMINAL = 'footclient'        # used for Ctrl+e -> nvim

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
c.content.notifications.enabled = 'ask'            # instead of True
c.content.cookies.accept = 'no-3rdparty'
c.content.pdfjs = True                              # view PDFs in-browser
c.tabs.mousewheel_switching = False                 # stops accidental tab switching in the sidebar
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
            # ── Opacity cycling ──
    # Each tuple is (r, g, b, base_alpha). Levels: glass -> solid -> extra clear
    LEVELS = [1.0, 'solid', 0.5]

    def lvl(color, scale):
        r, g, b, a = color
        a = 255 if scale == 'solid' else min(255, round(a * scale))
        return f'rgba({r}, {g}, {b}, {a})'

    OPACITY_TARGETS = {
            'colors.tabs.selected.odd.bg':            (49, 50, 68, 170),
            'colors.tabs.selected.even.bg':           (49, 50, 68, 170),
            'colors.tabs.pinned.selected.odd.bg':     (49, 50, 68, 170),
            'colors.tabs.pinned.selected.even.bg':    (49, 50, 68, 170),
            'colors.completion.item.selected.bg':     (49, 50, 68, 170),
            'colors.statusbar.normal.bg':             (24, 24, 37, 110),
            'colors.statusbar.command.bg':            (24, 24, 37, 110),
            'colors.completion.category.bg':          (24, 24, 37, 110),
            'colors.statusbar.insert.bg':             (166, 227, 161, 120),
            'colors.statusbar.passthrough.bg':        (137, 180, 250, 120),
            'colors.completion.even.bg':              (30, 30, 46, 140),
            'colors.completion.odd.bg':               (30, 30, 46, 140),
            'colors.messages.info.bg':                (30, 30, 46, 140),
            'colors.prompts.bg':                      (30, 30, 46, 140),
            'colors.tabs.bar.bg':                     (24, 24, 37, 110),
            'colors.tabs.odd.bg':                     (24, 24, 37, 110),   
            #'colors.tabs.bar.bg':                     (24, 24, 37, 110),
            #'colors.tabs.odd.bg':                     (24, 24, 37, 110),   
            }

    # Every setting cycles through its own list in lockstep, so they stay in sync
    cycle_cmd = ' ;; '.join(
            f'config-cycle -t {name} ' + ' '.join(f'"{lvl(col, s)}"' for s in LEVELS)
            for name, col in OPACITY_TARGETS.items()
            )
    reset_cmd = ' ;; '.join(
            f'set -t {name} "{lvl(col, LEVELS[0])}"'
            for name, col in OPACITY_TARGETS.items()
            )

    config.bind('<Space>a', cycle_cmd)                                  # cycle opacity
    config.bind('<Space>A', reset_cmd + ' ;; message-info "glass reset"')  # back to default

        

# ───────────────────────── Editor: nvim ─────────────────────────
c.editor.command = [
    'sh', '-c',
    f'{TERMINAL} nvim "$0" -c "normal $1G$2l"',
    '{file}', '{line}', '{column0}',
]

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

# Dev
config.bind('<Space>i', 'devtools')                 # inspector (default is also `wi`)
config.bind('<Space>I', 'devtools window')          # inspector in its own window
config.bind('<Space>s', 'view-source')              # default is `gf`
config.bind('<Space>j', 'config-cycle -p -t -u *://{url:host}/* content.javascript.enabled ;; reload')
config.bind('<Space>P', 'open -p')                  # private window, handy for testing logged-out

# Markdown
config.bind(',m', 'spawn --userscript md-view')                   # render current page
config.bind(',M', 'hint links userscript md-view')                # render a hinted link
config.bind(',e', 'spawn {TERMINAL} nvim {url:pathquery}')             # optional: edit local file in nvim
# Markdown viewer: allow remote images, only for rendered pages
config.set('content.local_content_can_access_remote_urls', True,
           f'file://{HOME}/.cache/qutebrowser-md/*')

config.bind(',g', 'spawn --userscript gh-repo')
config.bind(',n', 'spawn --userscript note-url')
config.bind(',N', f'spawn {TERMINAL} nvim {HOME}/Documents/notes/links.md')
