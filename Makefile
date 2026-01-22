.PHONY: help install install-dev format lint test test-cov clean run pre-commit

help:  ## Show this help message
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install:  ## Install production dependencies
	pip install -r requirements.txt

install-dev:  ## Install development dependencies
	pip install -r requirements.txt
	pip install -e ".[dev]"
	pip install pre-commit
	pre-commit install

format:  ## Format code with Black
	black .
	ruff check --fix .

lint:  ## Run linting checks
	black --check .
	ruff check .

test:  ## Run tests
	pytest

test-cov:  ## Run tests with coverage report
	pytest --cov=src --cov-report=html --cov-report=term
	@echo "Coverage report generated in htmlcov/index.html"

test-watch:  ## Run tests in watch mode
	pytest-watch

clean:  ## Remove build artifacts and cache files
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name ".ruff_cache" -exec rm -rf {} +
	find . -type d -name "htmlcov" -exec rm -rf {} +
	find . -type f -name ".coverage" -delete
	find . -type f -name "*.pyc" -delete
	rm -rf build/ dist/

run:  ## Run the Streamlit application
	streamlit run app/streamlit_app.py

run-legacy:  ## Run the legacy app.py file
	streamlit run app.py

pre-commit:  ## Run all pre-commit checks
	pre-commit run --all-files

check:  ## Run format, lint, and test
	@echo "Running code formatting..."
	@make format
	@echo "\nRunning linting checks..."
	@make lint
	@echo "\nRunning tests..."
	@make test

ci:  ## Simulate CI pipeline locally
	@echo "=== Running CI checks locally ==="
	@echo "\n1. Code formatting check..."
	@black --check .
	@echo "\n2. Linting check..."
	@ruff check .
	@echo "\n3. Running tests with coverage..."
	@pytest --cov=src --cov-report=term
	@echo "\n=== All CI checks passed! ==="

build:  ## Build distribution packages
	python -m build

docker-build:  ## Build Docker image (if Dockerfile exists)
	docker build -t scratchy:latest .

docker-run:  ## Run Docker container
	docker run -p 8501:8501 scratchy:latest
