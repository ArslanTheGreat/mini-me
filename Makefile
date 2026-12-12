# Repo-level shortcuts. The tools live in .tools/, installed by scripts/setup_tools.sh.
#   make sourcemap   write sourcemap.json for the beta tree, so the linter can follow requires
#   make lint        run luau-lsp with the Roblox definitions and the sourcemap

TOOLS := .tools
BETA  := projects/hidden-gems-beta
MAP   := sourcemap.json

.PHONY: sourcemap lint

$(TOOLS)/rojo $(TOOLS)/luau-lsp $(TOOLS)/globalTypes.d.luau:
	@echo "missing $@: run 'bash scripts/setup_tools.sh rojo luau-lsp'" >&2
	@exit 2

sourcemap: $(TOOLS)/rojo
	cd $(BETA) && ../../$(TOOLS)/rojo sourcemap default.project.json -o ../../$(MAP)

lint: $(TOOLS)/luau-lsp $(TOOLS)/globalTypes.d.luau sourcemap
	cd $(BETA) && ../../$(TOOLS)/luau-lsp analyze \
		--definitions=../../$(TOOLS)/globalTypes.d.luau \
		--sourcemap=../../$(MAP) \
		$$(find src -name '*.luau')
