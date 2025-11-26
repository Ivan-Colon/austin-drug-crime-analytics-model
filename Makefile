PYTHON ?= python3
VENV_DIR ?= .venv
ACTIVATE = . $(VENV_DIR)/bin/activate

.PHONY: setup install data notebook clean docker-build docker-run

setup:
	$(PYTHON) -m venv $(VENV_DIR)
	$(ACTIVATE); pip install --upgrade pip

install:
	$(ACTIVATE); pip install -r requirements.txt

data:
	$(ACTIVATE); python scripts/prepare_data.py $(DATA_ARGS)

notebook:
	$(ACTIVATE); mkdir -p reports; jupyter nbconvert --to notebook --execute notebooks/DrugFormation.ipynb --output DrugFormation-executed.ipynb --output-dir reports

clean:
	rm -rf $(VENV_DIR)
	rm -rf .ipynb_checkpoints

docker-build:
	docker build -t austin-drug-crime-analytics .

docker-run:
	docker run --rm -it -p 8888:8888 -v "$(shell pwd)":/app austin-drug-crime-analytics
