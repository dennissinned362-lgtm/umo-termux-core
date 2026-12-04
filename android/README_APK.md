# UMO Android App (APK) Path

This folder is the beginning of turning UMO into a real installable Android application.

## Current Strategy

**Phase 1 (Ready now):** Termux + Widget + Boot (feels like an app)
**Phase 2 (Next):** Simple WebView APK that loads the local Flask UI
**Phase 3:** Full native experience (notifications, background service, etc.)

## Recommended Approach for First Real APK

Use a lightweight WebView wrapper that points to `http://127.0.0.1:5000` while the Termux backend runs, or eventually embed a local server.

### Tools we can use later:
- Buildozer + Kivy / KivyMD
- BeeWare Briefcase
- Simple Android Studio WebView project
- Capacitor / Cordova style wrapper

## Status
- Home screen launcher (`scripts/UMO-App.sh`) is live
- Boot + notification system is live
- APK development structure started here

When you are ready to build the actual APK, we will expand this folder with the project files.
