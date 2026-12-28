from pathlib import Path
p=Path(__file__).resolve().parents[1]
proj=p/'TapTest.xcodeproj'
proj.mkdir(exist_ok=True)
(proj/'project.pbxproj').write_text('''// !$*UTF8*$!
{
 archiveVersion = 1;
 classes = {};
 objectVersion = 56;
 objects = {
  A00000000000000000000001 = {isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = "TapTest/TapTestApp.swift"; sourceTree = "<group>"; };
  A00000000000000000000002 = {isa = PBXFileReference; lastKnownFileType = folder.assetcatalog; path = "TapTest/Assets.xcassets"; sourceTree = "<group>"; };
  A00000000000000000000003 = {isa = PBXFileReference; lastKnownFileType = text.plist.xml; path = "TapTest/Info.plist"; sourceTree = "<group>"; };
  A00000000000000000000004 = {isa = PBXFileReference; explicitFileType = wrapper.application; includeInIndex = 0; path = TapTest.app; sourceTree = BUILT_PRODUCTS_DIR; };
  A00000000000000000000005 = {isa = PBXBuildFile; fileRef = A00000000000000000000001; };
  A00000000000000000000006 = {isa = PBXBuildFile; fileRef = A00000000000000000000002; };
  A00000000000000000000007 = {isa = PBXGroup; children = (A00000000000000000000001,A00000000000000000000002,A00000000000000000000003,A00000000000000000000008,); sourceTree = "<group>"; };
  A00000000000000000000008 = {isa = PBXGroup; children = (A00000000000000000000004,); name = Products; sourceTree = "<group>"; };
  A00000000000000000000009 = {isa = PBXSourcesBuildPhase; buildActionMask = 2147483647; files = (A00000000000000000000005,); runOnlyForDeploymentPostprocessing = 0; };
  A00000000000000000000010 = {isa = PBXResourcesBuildPhase; buildActionMask = 2147483647; files = (A00000000000000000000006,); runOnlyForDeploymentPostprocessing = 0; };
  A00000000000000000000011 = {isa = PBXFrameworksBuildPhase; buildActionMask = 2147483647; files = (); runOnlyForDeploymentPostprocessing = 0; };
  A00000000000000000000012 = {isa = PBXNativeTarget; buildConfigurationList = A00000000000000000000016; buildPhases = (A00000000000000000000009,A00000000000000000000011,A00000000000000000000010,); buildRules = (); dependencies = (); name = TapTest; productName = TapTest; productReference = A00000000000000000000004; productType = "com.apple.product-type.application"; };
  A00000000000000000000013 = {isa = PBXProject; attributes = { LastUpgradeCheck = 1600; }; buildConfigurationList = A00000000000000000000015; compatibilityVersion = "Xcode 14.0"; developmentRegion = ru; hasScannedForEncodings = 0; knownRegions = (ru,en,Base); mainGroup = A00000000000000000000007; productRefGroup = A00000000000000000000008; projectDirPath = ""; projectRoot = ""; targets = (A00000000000000000000012,); };
  A00000000000000000000015 = {isa = XCConfigurationList; buildConfigurations = (A00000000000000000000017,A00000000000000000000018,); defaultConfigurationIsVisible = 0; defaultConfigurationName = Release; };
  A00000000000000000000016 = {isa = XCConfigurationList; buildConfigurations = (A00000000000000000000019,A00000000000000000000020,); defaultConfigurationIsVisible = 0; defaultConfigurationName = Release; };
  A00000000000000000000017 = {isa = XCBuildConfiguration; name = Debug; buildSettings = { IPHONEOS_DEPLOYMENT_TARGET = 16.0; SDKROOT = iphoneos; SWIFT_VERSION = 5.0; }; };
  A00000000000000000000018 = {isa = XCBuildConfiguration; name = Release; buildSettings = { IPHONEOS_DEPLOYMENT_TARGET = 16.0; SDKROOT = iphoneos; SWIFT_VERSION = 5.0; }; };
  A00000000000000000000019 = {isa = XCBuildConfiguration; name = Debug; buildSettings = { PRODUCT_NAME = TapTest; PRODUCT_BUNDLE_IDENTIFIER = com.kirill.taptest; INFOPLIST_FILE = TapTest/Info.plist; GENERATE_INFOPLIST_FILE = NO; TARGETED_DEVICE_FAMILY = 1; SWIFT_VERSION = 5.0; ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon; CODE_SIGN_STYLE = Automatic; SWIFT_OPTIMIZATION_LEVEL = "-Onone"; }; };
  A00000000000000000000020 = {isa = XCBuildConfiguration; name = Release; buildSettings = { PRODUCT_NAME = TapTest; PRODUCT_BUNDLE_IDENTIFIER = com.kirill.taptest; INFOPLIST_FILE = TapTest/Info.plist; GENERATE_INFOPLIST_FILE = NO; TARGETED_DEVICE_FAMILY = 1; SWIFT_VERSION = 5.0; ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon; CODE_SIGN_STYLE = Automatic; SWIFT_OPTIMIZATION_LEVEL = "-O"; }; };
 };
 rootObject = A00000000000000000000013;
}
''')
scheme=proj/'xcshareddata/xcschemes/TapTest.xcscheme'
scheme.parent.mkdir(parents=True,exist_ok=True)
b='<BuildableReference BuildableIdentifier="primary" BlueprintIdentifier="A00000000000000000000012" BuildableName="TapTest.app" BlueprintName="TapTest" ReferencedContainer="container:TapTest.xcodeproj"/>'
scheme.write_text(f'''<?xml version="1.0" encoding="UTF-8"?>
<Scheme LastUpgradeVersion="1600" version="1.7">
<BuildAction parallelizeBuildables="YES"><BuildActionEntries><BuildActionEntry buildForTesting="YES" buildForRunning="YES" buildForProfiling="YES" buildForArchiving="YES" buildForAnalyzing="YES">{b}</BuildActionEntry></BuildActionEntries></BuildAction>
<LaunchAction buildConfiguration="Debug" selectedDebuggerIdentifier="Xcode.DebuggerFoundation.Debugger.LLDB" selectedLauncherIdentifier="Xcode.DebuggerFoundation.Launcher.LLDB" launchStyle="0"><BuildableProductRunnable runnableDebuggingMode="0">{b}</BuildableProductRunnable></LaunchAction>
<ArchiveAction buildConfiguration="Release" revealArchiveInOrganizer="YES"/>
</Scheme>
''')
