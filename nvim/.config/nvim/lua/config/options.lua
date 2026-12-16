local options = {
	laststatus = 3,
	-- cmdheight = 0,
	ruler = false,
	showmode = false,
	showcmd = false,
	mouse = "a",
	clipboard = "unnamedplus",
	history = 100,
	swapfile = false,
	spell = true,
	backup = false,
	undofile = true,
	cursorline = true,
	smoothscroll = true,
	title = true,
	-- project name (cwd) + filename
	titlestring = "%{expand('%:p:h:t')}/%t%( %M%)", -- tmux/tmux-status
	breakindent = true,
	number = true,
	relativenumber = true,
	numberwidth = 4,

	smarttab = true,
	cindent = true,
	autoindent = true,
	tabstop = 4,
	shiftwidth = 4, -- Match tabstop so >>, <<, and cindent don't default to 8

	foldmethod = "manual", -- Default to manual at startup; Treesitter sets foldexpr per-buffer
	foldlevel = 99,

	termguicolors = true,

	ignorecase = true,
	smartcase = true,

	conceallevel = 2,
	concealcursor = "nc",

	splitkeep = "screen",
	confirm = true,

	-- Configure how new splits should be opened
	splitright = true,
	splitbelow = true,
}

for k, v in pairs(options) do
	vim.opt[k] = v
end

-- Use OSC 52 automatically over SSH (copy -> foot clipboard, paste -> internal register)
if vim.env.SSH_CONNECTION then
	local osc52 = require("vim.ui.clipboard.osc52")
	local function paste()
		return {
			vim.fn.split(vim.fn.getreg(""), "\n"),
			vim.fn.getregtype(""),
		}
	end
	vim.g.clipboard = {
		name = "OSC 52",
		copy = {
			["+"] = osc52.copy("+"),
			["*"] = osc52.copy("*"),
		},
		paste = {
			["+"] = paste,
			["*"] = paste,
		},
	}
end

vim.opt.sessionoptions:append("localoptions")

vim.diagnostic.config({
	signs = true,
	virtual_text = {
		prefix = "●",
		spacing = 2,
		source = "if_many",
	},
	underline = true,
	update_in_insert = true,
	severity_sort = true,
	float = {
		focused = false,
		style = "minimal",
		border = "rounded",
		source = "always",
		header = "",
		prefix = "",
	},
})
