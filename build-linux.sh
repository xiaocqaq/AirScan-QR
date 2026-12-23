#!/usr/bin/env bash
set -euo pipefail

version="$(python -c "from build_metadata import product_version; print(product_version('version_info.txt'))")"
artifact="AirScan-QR-${version}-linux-x86_64"

python -m pip install --upgrade pip
python -m pip install -r requirements.txt pyinstaller
rm -rf build dist dist-linux
python -m PyInstaller --noconfirm AirScan-QR-linux.spec

mkdir -p dist-linux
cp "dist/AirScan-QR-${version}" "dist-linux/${artifact}"
chmod +x "dist-linux/${artifact}"
tar -C dist-linux -czf "dist-linux/${artifact}.tar.gz" "${artifact}"
echo "Built dist-linux/${artifact}.tar.gz"
