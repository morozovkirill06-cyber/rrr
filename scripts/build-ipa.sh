#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
xcodebuild -version
xcodebuild -project TapTest.xcodeproj -scheme TapTest -configuration Release -sdk iphoneos -destination 'generic/platform=iOS' -derivedDataPath "$PWD/build/DerivedData" ARCHS=arm64 CODE_SIGNING_ALLOWED=NO CODE_SIGNING_REQUIRED=NO CODE_SIGN_IDENTITY="" build
app="$PWD/build/DerivedData/Build/Products/Release-iphoneos/TapTest.app"
test -f "$app/TapTest"
xcrun lipo "$app/TapTest" -verify_arch arm64
mkdir -p build/package/Payload
rm -rf build/package/Payload/TapTest.app
ditto "$app" build/package/Payload/TapTest.app
packaged_app="build/package/Payload/TapTest.app"
if codesign -dv "$packaged_app" 2>/dev/null; then
    codesign --remove-signature "$packaged_app"
fi
rm -f build/TapTest-unsigned.ipa
(cd build/package && zip -qr ../TapTest-unsigned.ipa Payload)
unzip -t build/TapTest-unsigned.ipa
(cd build && shasum -a 256 TapTest-unsigned.ipa > TapTest-unsigned.ipa.sha256)
python3 scripts/verify-ipa.py build/TapTest-unsigned.ipa
