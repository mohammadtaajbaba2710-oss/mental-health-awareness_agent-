#!/bin/bash
# ============================================================
#  MindBridge AI — Linux/macOS Setup Helper
# ============================================================

set -e

echo ""
echo "==================================================="
echo " MindBridge AI — Dependency Installer"
echo "==================================================="
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] python3 not found. Install Python 3.10+ first."
    exit 1
fi

PY_VER=$(python3 -c "import sys; print(sys.version_info.major*10+sys.version_info.minor)")
if [ "$PY_VER" -lt 310 ]; then
    echo "[ERROR] Python 3.10+ required. Found: $(python3 --version)"
    exit 1
fi

echo "[OK] $(python3 --version)"
echo ""

# Create venv
echo "Creating virtual environment..."
python3 -m venv venv
echo "[OK] Virtual environment created."
echo ""

# Install
echo "Installing dependencies..."
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "==================================================="
echo " [SUCCESS] All dependencies installed!"
echo "==================================================="
echo ""
echo "To run the application:"
echo "  source venv/bin/activate"
echo "  python app.py"
echo ""
echo "Then open: http://localhost:5000"
