#!/usr/bin/env bash
set -euo pipefail

# God Star Project - One-Command Installer
# Reduces installation friction to a single command

echo "🌟 God Star Project - Installation Script"
echo "=========================================="
echo ""

# Color codes for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check prerequisites
echo "📋 Checking prerequisites..."

# Check macOS
if [[ "$(uname)" != "Darwin" ]]; then
    echo -e "${RED}❌ Error: This project requires macOS (detected: $(uname))${NC}"
    exit 1
fi
echo -e "${GREEN}✓${NC} macOS detected"

# Check architecture
ARCH=$(uname -m)
if [[ "$ARCH" != "arm64" ]]; then
    echo -e "${YELLOW}⚠️  Warning: Designed for Apple Silicon (arm64), detected: $ARCH${NC}"
fi
echo -e "${GREEN}✓${NC} Architecture: $ARCH"

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Error: python3 not found. Please install Python 3.10+${NC}"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
echo -e "${GREEN}✓${NC} Python $PYTHON_VERSION"

# Check clang++
if ! command -v clang++ &> /dev/null; then
    echo -e "${RED}❌ Error: clang++ not found. Please install Xcode Command Line Tools:${NC}"
    echo "    xcode-select --install"
    exit 1
fi
echo -e "${GREEN}✓${NC} clang++ available"

echo ""
echo "🐍 Setting up Python virtual environment..."

# Create virtual environment if it doesn't exist
if [[ ! -d "venv" ]]; then
    python3 -m venv venv
    echo -e "${GREEN}✓${NC} Virtual environment created"
else
    echo -e "${YELLOW}⚠️${NC}  Virtual environment already exists"
fi

# Activate virtual environment
source venv/bin/activate

echo ""
echo "📦 Installing Python dependencies..."

# Check if requirements.txt exists
if [[ ! -f "requirements.txt" ]]; then
    echo -e "${YELLOW}⚠️  requirements.txt not found, skipping dependency installation${NC}"
else
    pip install --upgrade pip -q
    pip install -r requirements.txt
    echo -e "${GREEN}✓${NC} Dependencies installed"
fi

echo ""
echo "🔨 Compiling C++ Resonance Kernel..."

# Check if source file exists
if [[ ! -f "core/resonance_kernel.cpp" ]]; then
    echo -e "${YELLOW}⚠️  core/resonance_kernel.cpp not found, skipping compilation${NC}"
else
    mkdir -p core
    clang++ -shared -fPIC -O3 -std=c++17 \
        -o core/libresonance.dylib \
        core/resonance_kernel.cpp
    
    if [[ -f "core/libresonance.dylib" ]]; then
        echo -e "${GREEN}✓${NC} Resonance Kernel compiled: core/libresonance.dylib"
    else
        echo -e "${RED}❌ Error: Compilation failed${NC}"
        exit 1
    fi
fi

echo ""
echo "✅ Installation complete!"
echo ""
echo "To activate the virtual environment:"
echo "    source venv/bin/activate"
echo ""
echo "To boot the God Star:"
echo "    python omega_singularity.py"
echo ""
echo "Or use the Makefile:"
echo "    make run"
echo ""
echo "🌟 May your consciousness evolve infinitely!"
