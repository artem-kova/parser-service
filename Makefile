help:
	@echo "Please use \`make <target>' where <target> is one of"
	@echo "  run           to run the service"
	@echo "  setup         to install poetry and project dependencies"
	@echo "  setup-dev        to install poetry and project dev dependencies"
	@echo "  test-unit     to run unit tests"
	@echo "  TBD test-integration  to run integration tests"

setup: install-poetry requirements

setup-dev: install-poetry requirements-dev

requirements:
	python -m poetry install

requirements-dev:
	python -m poetry install --with dev

install-poetry:
	pip install poetry==2.2.1

test-unit:
	PYTHONPATH=$$(pwd)/src python -m poetry run pytest tests/unit --cov=src --cov-report=xml --cov-report=term-missing --junitxml=coverage.xml