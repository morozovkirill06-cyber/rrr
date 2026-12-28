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
  A00000000000000000000007 = {isa = PBXGroup; children = (A00000000000000000000001,A00000000000000000000002,A00000000000000000000003,A00000000000000000000021,A00000000000000000000008,); sourceTree = "<group>"; };
  A00000000000000000000008 = {isa = PBXGroup; children = (A00000000000000000000004,A00000000000000000000022,); name = Products; sourceTree = "<group>"; };
  A00000000000000000000009 = {isa = PBXSourcesBuildPhase; buildActionMask = 2147483647; files = (A00000000000000000000005,); runOnlyForDeploymentPostprocessing = 0; };
  A00000000000000000000010 = {isa = PBXResourcesBuildPhase; buildActionMask = 2147483647; files = (A00000000000000000000006,); runOnlyForDeploymentPostprocessing = 0; };
  A00000000000000000000011 = {isa = PBXFrameworksBuildPhase; buildActionMask = 2147483647; files = (); runOnlyForDeploymentPostprocessing = 0; };
  A00000000000000000000012 = {isa = PBXNativeTarget; buildConfigurationList = A00000000000000000000016; buildPhases = (A00000000000000000000009,A00000000000000000000011,A00000000000000000000010,); buildRules = (); dependencies = (); name = TapTest; productName = TapTest; productReference = A00000000000000000000004; productType = "com.apple.product-type.application"; };
  A00000000000000000000013 = {isa = PBXProject; attributes = { LastUpgradeCheck = 1600; TargetAttributes = { A00000000000000000000026 = { TestTargetID = A00000000000000000000012; }; }; }; buildConfigurationList = A00000000000000000000015; compatibilityVersion = "Xcode 14.0"; developmentRegion = ru; hasScannedForEncodings = 0; knownRegions = (ru,en,Base); mainGroup = A00000000000000000000007; productRefGroup = A00000000000000000000008; projectDirPath = ""; projectRoot = ""; targets = (A00000000000000000000012,A00000000000000000000026,); };
  A00000000000000000000015 = {isa = XCConfigurationList; buildConfigurations = (A00000000000000000000017,A00000000000000000000018,); defaultConfigurationIsVisible = 0; defaultConfigurationName = Release; };
  A00000000000000000000016 = {isa = XCConfigurationList; buildConfigurations = (A00000000000000000000019,A00000000000000000000020,); defaultConfigurationIsVisible = 0; defaultConfigurationName = Release; };
  A00000000000000000000017 = {isa = XCBuildConfiguration; name = Debug; buildSettings = { IPHONEOS_DEPLOYMENT_TARGET = 16.0; SDKROOT = iphoneos; SWIFT_VERSION = 5.0; }; };
  A00000000000000000000018 = {isa = XCBuildConfiguration; name = Release; buildSettings = { IPHONEOS_DEPLOYMENT_TARGET = 16.0; SDKROOT = iphoneos; SWIFT_VERSION = 5.0; }; };
  A00000000000000000000019 = {isa = XCBuildConfiguration; name = Debug; buildSettings = { PRODUCT_NAME = TapTest; PRODUCT_BUNDLE_IDENTIFIER = com.kirill.taptest; INFOPLIST_FILE = TapTest/Info.plist; GENERATE_INFOPLIST_FILE = NO; TARGETED_DEVICE_FAMILY = 1; SWIFT_VERSION = 5.0; ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon; CODE_SIGN_STYLE = Automatic; SWIFT_OPTIMIZATION_LEVEL = "-Onone"; }; };
  A00000000000000000000020 = {isa = XCBuildConfiguration; name = Release; buildSettings = { PRODUCT_NAME = TapTest; PRODUCT_BUNDLE_IDENTIFIER = com.kirill.taptest; INFOPLIST_FILE = TapTest/Info.plist; GENERATE_INFOPLIST_FILE = NO; TARGETED_DEVICE_FAMILY = 1; SWIFT_VERSION = 5.0; ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon; CODE_SIGN_STYLE = Automatic; SWIFT_OPTIMIZATION_LEVEL = "-O"; }; };
  A00000000000000000000021 = {isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = "TapTestUITests/TapTestUITests.swift"; sourceTree = "<group>"; };
  A00000000000000000000022 = {isa = PBXFileReference; explicitFileType = wrapper.cfbundle; includeInIndex = 0; path = TapTestUITests.xctest; sourceTree = BUILT_PRODUCTS_DIR; };
  A00000000000000000000023 = {isa = PBXBuildFile; fileRef = A00000000000000000000021; };
  A00000000000000000000024 = {isa = PBXSourcesBuildPhase; buildActionMask = 2147483647; files = (A00000000000000000000023,); runOnlyForDeploymentPostprocessing = 0; };
  A00000000000000000000025 = {isa = PBXTargetDependency; target = A00000000000000000000012; targetProxy = A00000000000000000000030; };
  A00000000000000000000026 = {isa = PBXNativeTarget; buildConfigurationList = A00000000000000000000027; buildPhases = (A00000000000000000000024,); buildRules = (); dependencies = (A00000000000000000000025,); name = TapTestUITests; productName = TapTestUITests; productReference = A00000000000000000000022; productType = "com.apple.product-type.bundle.ui-testing"; };
  A00000000000000000000027 = {isa = XCConfigurationList; buildConfigurations = (A00000000000000000000028,A00000000000000000000029,); defaultConfigurationIsVisible = 0; defaultConfigurationName = Release; };
  A00000000000000000000028 = {isa = XCBuildConfiguration; name = Debug; buildSettings = { GENERATE_INFOPLIST_FILE = YES; PRODUCT_NAME = TapTestUITests; PRODUCT_BUNDLE_IDENTIFIER = com.kirill.taptest.uitests; TARGETED_DEVICE_FAMILY = 1; TEST_TARGET_NAME = TapTest; }; };
  A00000000000000000000029 = {isa = XCBuildConfiguration; name = Release; buildSettings = { GENERATE_INFOPLIST_FILE = YES; PRODUCT_NAME = TapTestUITests; PRODUCT_BUNDLE_IDENTIFIER = com.kirill.taptest.uitests; TARGETED_DEVICE_FAMILY = 1; TEST_TARGET_NAME = TapTest; }; };
  A00000000000000000000030 = {isa = PBXContainerItemProxy; containerPortal = A00000000000000000000013; proxyType = 1; remoteGlobalIDString = A00000000000000000000012; remoteInfo = TapTest; };
 };
 rootObject = A00000000000000000000013;
}
''')
scheme=proj/'xcshareddata/xcschemes/TapTest.xcscheme'
scheme.parent.mkdir(parents=True,exist_ok=True)
b='<BuildableReference BuildableIdentifier="primary" BlueprintIdentifier="A00000000000000000000012" BuildableName="TapTest.app" BlueprintName="TapTest" ReferencedContainer="container:TapTest.xcodeproj"/>'
test='<BuildableReference BuildableIdentifier="primary" BlueprintIdentifier="A00000000000000000000026" BuildableName="TapTestUITests.xctest" BlueprintName="TapTestUITests" ReferencedContainer="container:TapTest.xcodeproj"/>'
scheme.write_text(f'''<?xml version="1.0" encoding="UTF-8"?>
<Scheme LastUpgradeVersion="1600" version="1.7">
<BuildAction parallelizeBuildables="YES"><BuildActionEntries><BuildActionEntry buildForTesting="YES" buildForRunning="YES" buildForProfiling="YES" buildForArchiving="YES" buildForAnalyzing="YES">{b}</BuildActionEntry></BuildActionEntries></BuildAction>
<TestAction buildConfiguration="Debug" selectedDebuggerIdentifier="Xcode.DebuggerFoundation.Debugger.LLDB" selectedLauncherIdentifier="Xcode.DebuggerFoundation.Launcher.LLDB">
  <Testables><TestableReference skipped="NO">{test}</TestableReference></Testables>
</TestAction>
<LaunchAction buildConfiguration="Debug" selectedDebuggerIdentifier="Xcode.DebuggerFoundation.Debugger.LLDB" selectedLauncherIdentifier="Xcode.DebuggerFoundation.Launcher.LLDB" launchStyle="0"><BuildableProductRunnable runnableDebuggingMode="0">{b}</BuildableProductRunnable></LaunchAction>
<ArchiveAction buildConfiguration="Release" revealArchiveInOrganizer="YES"/>
</Scheme>
''')
