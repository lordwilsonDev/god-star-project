#!/usr/bin/env bash
set -euo pipefail

# God Star Project - Development Environment Setup
# Installs development tools (linting, testing, type checking)

echo "🔧 God Star Project - Development Setup"
echo "========================================"
echo ""

GREEN='\033[0;32m'
NC='\033[0m'

# Ensure virtual environment exists
if [[ ! -d "venv" ]]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

source venv/bin/activate

echo "📦 Installing development dependencies..."

# Install main dependencies first
if [[ -f "requirements.txt" ]]; then
    pip install -r requirements.txt -q
fi

# Install dev dependencies
if [[ -f "requirements-dev.txt" ]]; then
    pip install -r requirements-dev.txt -q
else
    # Install common dev tools
    pip install -q \
        pytest>=7.4.0 \
        pytest-cov>=4.1.0 \
        ruff>=0.1.0 \
        mypy>=1.5.0
fi

echo -e "${GREEN}✓${NC} Development tools installed"

echo ""
echo "✅ Development environment ready!"
echo ""
echo "Available tools:"
echo "  • pytest       - Run tests"
echo "  • ruff check   - Lint code"
echo "  • ruff format  - Format code"
echo "  • mypy         - Type checking"
echo ""
echo "Run tests with:"
echo "    make test"
