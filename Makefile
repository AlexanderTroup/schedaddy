.PHONY: run install

run:
	uv run clockin greet User

install:
	uv sync
