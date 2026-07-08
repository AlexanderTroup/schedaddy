.PHONY: run install

run:
	PYTHONPATH=src python -m clockin $(ARGS)

install:
	pip install --editable .
