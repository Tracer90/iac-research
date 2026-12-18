#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail

pkg update
pkg install -y python git

python --version
git --version

echo
echo "Dependencies installed. From the repository root, run:"
echo "  python -m unittest discover -s tests -v"
echo "  python -m iac_core.cli init --home \"\$HOME/.local/share/shroomy-iac\""
