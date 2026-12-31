# Haunter Companion

A small Python + Kivy Android app scaffold with a GitHub Actions workflow that builds a **standalone debug APK**.

## What is included

- A dark, tabbed companion-app interface.
- A local movement sandbox with a boundary-handling demonstration.
- In-app animation preview buttons.
- Basic black-screen troubleshooting notes.
- `.github/workflows/build.yml` to build an APK on GitHub Actions.

## Important scope note

This is **not** a modified Among Us APK, game mod, injector, or anti-cheat bypass. It does not read or change Among Us memory/files, alter live matches, or prevent server-side kicks/disconnects. The movement and animation examples run only inside this standalone app.

## Build with GitHub Actions

1. Create an empty GitHub repository.
2. Extract this ZIP and upload/push its contents to the repository root.
3. Open the repository's **Actions** tab.
4. Select **Build Android APK** and choose **Run workflow** (or push to `main` / `master`).
5. When the workflow finishes, open its run and download the `haunter-companion-debug-apk` artifact.

The workflow builds a debug APK. It may take longer on the first run because Android build dependencies are downloaded and cached by the build environment only as provided by the runner.

## Build locally

Install Buildozer and its Android prerequisites, then run:

```bash
buildozer android debug
```

The APK is written to `bin/`.
