#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."

device="$(
    xcrun simctl list devices available --json | python3 -c '
import json
import sys

devices = [
    device
    for runtime, entries in json.load(sys.stdin)["devices"].items()
    if runtime.startswith("com.apple.CoreSimulator.SimRuntime.iOS-")
    for device in entries
    if device["name"].startswith("iPhone") and device["isAvailable"]
]
if not devices:
    sys.exit("No iPhone simulator with an installed iOS runtime")
device = next((entry for entry in devices if entry["name"] == "iPhone 14"), devices[0])
print("Testing on " + device["name"], file=sys.stderr)
print(device["udid"])
'
)"

xcodebuild -project TapTest.xcodeproj -scheme TapTest -configuration Debug \
    -destination "platform=iOS Simulator,id=$device" \
    -parallel-testing-enabled NO -derivedDataPath "$PWD/build/SimulatorData" test
