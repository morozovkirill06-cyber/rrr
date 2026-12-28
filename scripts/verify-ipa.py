import hashlib
import plistlib
import struct
import sys
from pathlib import Path
from zipfile import ZipFile


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_macho(binary):
    require(len(binary) >= 32, "Truncated Mach-O header")
    magic, cpu, subtype, filetype, commands, command_bytes = struct.unpack_from(
        "<6I", binary
    )
    require(magic == 0xFEEDFACF and cpu == 0x0100000C, "Expected 64-bit ARM Mach-O")
    require(subtype & 0x00FFFFFF == 0 and filetype == 2, "Expected arm64 executable")
    end = 32 + command_bytes
    require(end <= len(binary), "Truncated Mach-O load commands")
    offset = 32
    ios_device = False
    for _ in range(commands):
        require(offset + 8 <= end, "Incomplete load command")
        command, size = struct.unpack_from("<2I", binary, offset)
        require(size >= 8 and size % 8 == 0 and offset + size <= end, "Invalid command size")
        require(command != 0x1D, "Executable still has a code signature")
        if command == 0x32:  # LC_BUILD_VERSION
            require(size >= 24, "Truncated LC_BUILD_VERSION")
            platform, minimum_os = struct.unpack_from("<2I", binary, offset + 8)
            require(platform == 2, "Mach-O platform is not iOS device")
            require(minimum_os == 0x00100000, "Mach-O deployment target is not iOS 16.0")
            ios_device = True
        offset += size
    require(offset == end and ios_device, "Missing or invalid iOS device build metadata")


def verify_ipa(ipa):
    app = "Payload/TapTest.app/"
    with ZipFile(ipa) as archive:
        names = archive.namelist()
        require(len(names) == len(set(names)), "Duplicate ZIP entries")
        require(
            all(
                (name == "Payload/" or name.startswith(app))
                and not ({"..", "."} & set(name.split("/")))
                and "\\" not in name
                for name in names
            ),
            "Unexpected entries outside Payload/TapTest.app",
        )
        require(archive.testzip() is None, "ZIP CRC check failed")
        require(
            not any("_CodeSignature" in name.split("/") for name in names)
            and app + "embedded.mobileprovision" not in names,
            "Found a signature or provisioning profile in the app bundle",
        )
        info = plistlib.loads(archive.read(app + "Info.plist"))
        for key, expected in {
            "CFBundleDisplayName": "Tap Test",
            "CFBundleExecutable": "TapTest",
            "CFBundleIdentifier": "com.kirill.taptest",
            "CFBundlePackageType": "APPL",
            "CFBundleSupportedPlatforms": ["iPhoneOS"],
            "MinimumOSVersion": "16.0",
            "UIDeviceFamily": [1],
        }.items():
            require(info.get(key) == expected, f"Unexpected {key}: {info.get(key)!r}")
        verify_macho(archive.read(app + info["CFBundleExecutable"]))

    digest = hashlib.sha256(ipa.read_bytes()).hexdigest()
    checksum = ipa.with_suffix(".ipa.sha256").read_text(encoding="ascii").split()
    require(checksum == [digest, ipa.name], "SHA-256 checksum does not match")
    print("Payload/TapTest.app | com.kirill.taptest | iPhoneOS 16.0+ | arm64 | unsigned")
    print(f"SHA-256 {digest}")


if __name__ == "__main__":
    verify_ipa(Path(sys.argv[1]))
