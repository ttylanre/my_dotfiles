# shellcheck shell=bash
# Shared helpers for tmux-sessionizer and tmux-worktree.
# Install at ~/.config/tmux/lib.sh (sourced, never executed).

shopt -s nullglob

# --- Settings ---------------------------------------------------------
# Roots whose *children* are projects (~/Projects/foo, ~/Projects/bar, ...)
PROJECT_DIRS=("$HOME/Projects")
# Standalone projects that are themselves the project directory
EXTRA_PROJECTS=("$HOME/dotfiles")
# Sessions that should never show up in the switcher
HIDDEN_SESSIONS=(scratchpad)

# --- Naming -----------------------------------------------------------
# Keep this byte-for-byte identical to the old scripts so existing session
# names keep matching.
sanitize() {
	printf '%s' "$1" | tr './()' '___-' | tr -cd '[:alnum:]_-'
}

# session_name_for <project> <branch>  ->  proj(branch)
session_name_for() {
	printf '%s(%s)' "$(sanitize "$1")" "$(sanitize "$2")"
}

is_hidden_session() {
	local s
	for s in "${HIDDEN_SESSIONS[@]}"; do
		if [[ $1 == "$s" ]]; then
			return 0
		fi
	done
	return 1
}

# --- Projects ---------------------------------------------------------
# One absolute project path per line.
list_projects() {
	local root d
	for root in "${PROJECT_DIRS[@]}"; do
		[[ -d $root ]] || continue
		for d in "$root"/*/; do
			if [[ -d $d ]]; then
				printf '%s\n' "${d%/}"
			fi
		done
	done
	for d in "${EXTRA_PROJECTS[@]}"; do
		if [[ -d $d ]]; then
			printf '%s\n' "${d%/}"
		fi
	done
	return 0
}

# --- Git --------------------------------------------------------------
# worktrees_of <repo_dir>  ->  "branch<TAB>path" per worktree.
# The main checkout is always the first line.
worktrees_of() {
	git -C "$1" worktree list --porcelain 2>/dev/null | awk '
		/^worktree / { path = substr($0, 10); branch = "(detached)" }
		/^branch /   { branch = substr($0, 8); sub(/^refs\/heads\//, "", branch) }
		/^$/         { if (path != "") printf "%s\t%s\n", branch, path; path = "" }
		END          { if (path != "") printf "%s\t%s\n", branch, path }
	'
}

# --- tmux -------------------------------------------------------------
# ensure_session <name> <dir>: create the standard layout if it doesn't exist.
ensure_session() {
	tmux has-session -t "=$1" 2>/dev/null && return 0
	tmux new-session -ds "$1" -n editor -c "$2"
	tmux send-keys -t "=$1:editor" nvim Enter
	tmux new-window -t "=$1:" -n shell -c "$2"
	tmux select-window -t "=$1:editor"
}

# go_to <name>: attach (outside tmux) or switch-client (inside).
go_to() {
	if [[ -z ${TMUX:-} ]]; then
		tmux attach-session -t "=$1"
	else
		tmux switch-client -t "=$1"
	fi
}
