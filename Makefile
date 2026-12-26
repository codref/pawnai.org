.PHONY: serve build check guide-check
PAWN ?= ../parakeet
SALLAMA ?= ../sallama
SALLM ?= ../sallm-agent

serve:       ## Preview on http://127.0.0.1:1414; missing screenshots show as boxes
	npx hugo server --port 1414 --bind 127.0.0.1 --environment development

build:       ## Production build; fails on a missing screenshot, icon or guide page
	npx hugo --cleanDestinationDir --panicOnWarning

check: build ## Links, files, third-party requests and private words in public/
	python3 tools/check.py public
	cd $(PAWN) && .venv/bin/python demo/leaks.py $(CURDIR)/public

guide-check: ## Guide pages whose source document changed since they were written
	python3 tools/guide_check.py $(PAWN) $(SALLAMA) $(SALLM)

.PHONY: sallama-setup sallama-serve sallama-shots
sallama-setup: ## A separate SALLAMA for its screenshots; never touches the real one
	$(SALLAMA)/.venv/bin/python tools/sallama/demo.py setup

sallama-serve: ## Run it (stop it with Ctrl+C when the pictures are done)
	$(SALLAMA)/.venv/bin/python tools/sallama/demo.py serve

sallama-shots: ## Film the console, scan for private words, write assets/shots
	$(SALLAMA)/.venv/bin/python tools/sallama/film.py /tmp/sallama-svg
	cd $(PAWN) && .venv/bin/python demo/run.py python $(CURDIR)/tools/sallama/render.py /tmp/sallama-svg $(CURDIR)/assets/shots

.PHONY: sallm-diagrams
sallm-diagrams: ## Redraw the diagrams and the chart of the SALLM pages
	python3 tools/sallm/diagrams.py
