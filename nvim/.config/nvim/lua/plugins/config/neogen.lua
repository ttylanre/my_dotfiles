require("neogen").setup({
	enabled = true,
	input_after_comment = true,
	-- Use Neovim's built-in vim.snippet engine (no LuaSnip installed; pairs with blink.cmp)
	snippet_engine = "nvim",
	languages = {
		javascript = {
			templates = {
				annotation_convention = "jsdoc",
			},
		},
		typescript = {
			templates = {
				annotation_convention = "jsdoc",
			},
		},
		javascriptreact = {
			templates = {
				annotation_convention = "jsdoc",
			},
		},
		typescriptreact = {
			templates = {
				annotation_convention = "jsdoc",
			},
		},
		dart = {},
		lua = {},
		python = {},
	},
})
