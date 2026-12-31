[app]

# Standalone companion app; it does not modify or inject into Among Us.
title = Haunter Companion
package.name = hauntercompanion
package.domain = org.bluehaunter
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1.0
requirements = python3,kivy==2.3.1
orientation = portrait
fullscreen = 0

# Android build settings
android.api = 35
android.minapi = 23
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

# No special permissions are required by this standalone demo.

[buildozer]
log_level = 2
warn_on_root = 1
