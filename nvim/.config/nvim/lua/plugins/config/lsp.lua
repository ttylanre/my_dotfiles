-- LSP Configuration Setup

require("lspconfig")
local mason = require("mason")
local mason_lspconfig = require("mason-lspconfig")

-- Safe capabilities fallback for blink.cmp
local base_capabilities = vim.lsp.protocol.make_client_capabilities()
local has_blink, blink = pcall(require, "blink.cmp")
if has_blink then
	base_capabilities = blink.get_lsp_capabilities(base_capabilities)
end

-- Detect if we are running inside Termux
local is_termux = vim.env.PREFIX and vim.env.PREFIX:match("termux")

-- =========================
-- LSP keymaps
-- =========================

vim.api.nvim_create_autocmd("LspAttach", {
	callback = function(args)
		local bufnr = args.buf
		local opts = { noremap = true, silent = true, buffer = bufnr }

		vim.keymap.set(
			"n",
			"gd",
			vim.lsp.buf.definition,
			vim.tbl_extend("force", opts, { desc = "LSP: Go to definition" })
		)
		vim.keymap.set(
			"n",
			"K",
			vim.lsp.buf.hover,
			vim.tbl_extend("force", opts, { desc = "LSP: Hover documentation" })
		)
		vim.keymap.set(
			"n",
			"gr",
			vim.lsp.buf.references,
			vim.tbl_extend("force", opts, { desc = "LSP: Find references" })
		)
		vim.keymap.set("n", "<leader>lr", vim.lsp.buf.rename, vim.tbl_extend("force", opts, { desc = "LSP: Rename" }))
		vim.keymap.set(
			"n",
			"<leader>la",
			vim.lsp.buf.code_action,
			vim.tbl_extend("force", opts, { desc = "LSP: Code action" })
		)
		vim.keymap.set(
			"n",
			"<leader>ld",
			vim.diagnostic.open_float,
			vim.tbl_extend("force", opts, { desc = "LSP: Show diagnostics" })
		)
		-- vim.diagnostic.goto_prev/goto_next are deprecated in Nvim 0.10+; use jump()
		vim.keymap.set("n", "[d", function()
			vim.diagnostic.jump({ count = -1 })
		end, vim.tbl_extend("force", opts, { desc = "Diagnostic: Previous" }))
		vim.keymap.set("n", "]d", function()
			vim.diagnostic.jump({ count = 1 })
		end, vim.tbl_extend("force", opts, { desc = "Diagnostic: Next" }))
		vim.keymap.set(
			"n",
			"<leader>lh",
			vim.lsp.buf.signature_help,
			vim.tbl_extend("force", opts, { desc = "LSP: Signature help" })
		)
		vim.keymap.set(
			"n",
			"gi",
			vim.lsp.buf.implementation,
			vim.tbl_extend("force", opts, { desc = "LSP: Go to implementation" })
		)
		vim.keymap.set(
			"n",
			"<leader>lw",
			vim.lsp.buf.workspace_symbol,
			vim.tbl_extend("force", opts, { desc = "LSP: Workspace symbols" })
		)
	end,
})

-- =========================
-- Mason
-- =========================

local mason_ensure = {
	"pyright",
	"ts_ls",
	"omnisharp",
	"bashls",
	"html",
}

if not is_termux then
	table.insert(mason_ensure, "lua_ls")
	table.insert(mason_ensure, "clangd")
end

mason_lspconfig.setup({
	ensure_installed = mason_ensure,
})

-- =========================
-- LSP setup
-- =========================

local servers = {
	pyright = {},
	ts_ls = {},
	omnisharp = {},
	bashls = {},
	html = {},

	clangd = {
		capabilities = {
			offsetEncoding = { "utf-16" },
		},
	},

	lua_ls = {
		settings = {
			Lua = {
				diagnostics = { globals = { "vim" } },
				workspace = { checkThirdParty = false },
				telemetry = { enable = false },
			},
		},
	},
}

-- Note: all Mason ensure_installed entries are added above before mason_lspconfig.setup()
for server, config in pairs(servers) do
	config.capabilities = vim.tbl_deep_extend("force", base_capabilities, config.capabilities or {})
	vim.lsp.config(server, config)
	vim.lsp.enable(server)
end
