
PYTHON = python3
MAIN = PACMAN


.PHONY: install run debug lint lint-strict clean

install:
	$(PYTHON) -m pip install ./MiniLib/mlx-2.2-py3-none-any.whl ./MiniLib/mazegenerator-2.1.0-py3-none-any.whl flake8 mypy
run:
	$(PYTHON) $() $()

debug:
	$(PYTHON) -m pdb $() $()

lint:
	flake8 . --exclude=.venv,venv,build,dist,.git,__pycache__
	$(PYTHON) -m mypy . --exclude '\.venv' --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	flake8 . --exclude=.venv,venv,build,dist,.git,__pycache__,a_maze_ing-mlx.2.2
	$(PYTHON) -m mypy . --exclude '(\.venv|a_maze_ing-mlx\.2\.2)' --strict --ignore-missing-imports

clean:
	find . -type d -name "__pycache__" -prune -exec rm -rf {} +
	rm -rf .mypy_cache build dist *.egg-info