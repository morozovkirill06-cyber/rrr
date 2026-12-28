#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
xcodebuild -version
xcodebuild -project TapTest.xcodeproj -scheme TapTest -configuration Release -sdk iphoneos -destination 'generic/platform=iOS' -derivedDataPath "$PWD/build/DerivedData" CODE_SIGNING_ALLOWED=NO CODE_SIGNING_REQUIRED=NO CODE_SIGN_IDENTITY="" build
app="$PWD/build/DerivedData/Build/Products/Release-iphoneos/TapTest.app"
test -f "$app/TapTest"
xcrun lipo -verify_arch arm64 "$app/TapTest"
mkdir -p build/package/Payload
rm -rf build/package/Payload/TapTest.app
ditto "$app" build/package/Payload/TapTest.app
rm -f build/TapTest-unsigned.ipa
(cd build/package && zip -qr ../TapTest-unsigned.ipa Payload)
unzip -t build/TapTest-unsigned.ipa
(cd build && shasum -a 256 TapTest-unsigned.ipa > TapTest-unsigned.ipa.sha256)
