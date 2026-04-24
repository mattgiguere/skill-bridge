PYTHON ?= python3
VENV ?= .venv
VENV_PYTHON := $(VENV)/bin/python

.PHONY: help venv install-dev install run-help clean

help:
	@echo "Skill Bridge Make targets"
	@echo ""
	@echo "  make venv         Create a local virtual environment"
	@echo "  make install-dev  Install the package into .venv in editable mode"
	@echo "  make install      Install a user-level skill-bridge command with pip --user"
	@echo "  make run-help     Run the CLI help using the local source tree"
	@echo "  make clean        Remove common local build artifacts"

$(VENV_PYTHON):
	$(PYTHON) -m venv $(VENV)
	$(VENV_PYTHON) -m pip install --upgrade pip

venv: $(VENV_PYTHON)

install-dev: $(VENV_PYTHON)
	$(VENV_PYTHON) -m pip install -e .

install:
	$(PYTHON) -m pip install --user .

run-help:
	PYTHONPATH=src $(PYTHON) -m skill_bridge.cli --help

clean:
	rm -rf $(VENV) build dist src/*.egg-info src/skill_bridge/__pycache__
