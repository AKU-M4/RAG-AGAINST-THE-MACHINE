export UV_CACHE_DIR=/home/adkaid-s/goinfre/uv_cache
export HF_HOME="/home/adkaid-s/goinfre/huggingface_cache"

install:
	uv sync

run:
	uv run python -m src

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	rm -rf .mypy_cache
	rm -rf .pytest_cache

.PHONY: install clean run debug lint lint-strict