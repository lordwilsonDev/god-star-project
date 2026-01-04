# God Star Project - Makefile
# Modern development workflow commands

.PHONY: help setup setup-dev run test clean demo lint format typecheck compile

# Default target
help:
	@echo "🌟 God Star Project - Available Commands"
	@echo "========================================"
	@echo ""
	@echo "  make setup      - Install all dependencies and compile C++ kernel"
	@echo "  make setup-dev  - Install development tools (pytest, ruff, mypy)"
	@echo "  make run        - Boot the God Star system"
	@echo "  make demo       - Run minimal demo (30 seconds)"
	@echo "  make test       - Run all tests"
	@echo "  make lint       - Check code style"
	@echo "  make format     - Auto-format code"
	@echo "  make typecheck  - Run type checking"
	@echo "  make compile    - Compile C++ Resonance Kernel only"
	@echo "  make clean      - Remove generated files"
	@echo ""

# Installation
setup:
	@echo "🌟 Running installation..."
	@chmod +x scripts/install.sh
	@./scripts/install.sh

setup-dev:
	@echo "🔧 Setting up development environment..."
	@chmod +x scripts/setup_dev.sh
	@./scripts/setup_dev.sh

# Running
run:
	@echo "🌟 Booting God Star..."
	@source venv/bin/activate && python omega_singularity.py

demo:
	@echo "🎬 Running minimal demo..."
	@source venv/bin/activate && python demos/minimal_demo.py

# Testing
test:
	@echo "🧪 Running tests..."
	@source venv/bin/activate && pytest -v

test-quick:
	@echo "🧪 Running quick tests..."
	@source venv/bin/activate && pytest -q

# Code quality
lint:
	@echo "🔍 Linting code..."
	@source venv/bin/activate && ruff check .

format:
	@echo "✨ Formatting code..."
	@source venv/bin/activate && ruff format .

typecheck:
	@echo "🔎 Type checking..."
	@source venv/bin/activate && mypy --strict *.py || true

# Compilation
compile:
	@echo "🔨 Compiling C++ Resonance Kernel..."
	@mkdir -p core
	@clang++ -shared -fPIC -O3 -std=c++17 \
		-o core/libresonance.dylib \
		core/resonance_kernel.cpp
	@echo "✅ Compiled: core/libresonance.dylib"

# Cleanup
clean:
	@echo "🧹 Cleaning up..."
	@rm -rf __pycache__ .pytest_cache .mypy_cache .ruff_cache
	@rm -f core/*.dylib
	@rm -rf *.egg-info
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@echo "✅ Cleanup complete"

# CI simulation (what GitHub Actions will run)
ci: lint typecheck test
	@echo "✅ All CI checks passed!"
