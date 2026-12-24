# AGENTS.md

This file provides guidance to coding agents (opencode, Cline, etc.) working in this repository.

## Project Overview

**The Whispering Wilds (Kaattu Vazhi / Thadam)** is a Unity 6 open-world narrative exploration game set across Tamil Nadu, India. It combines a 3D Unity HDRP client with a Node.js multiplayer/cloud-save backend and a rich set of data/asset verification scripts.

- Engine: Unity 6 (HDRP), C# gameplay scripts under `unity/Assets/_Project/Scripts`.
- Backend: Node.js/Express + Socket.io + Firebase + PostgreSQL (`server/`, `server.js`).
- Tooling: Node verification scripts (`scripts/`, `tools/`) for assets, animations, textures, data integrity, builds.
- Localization: English + Tamil (`LocalizationManager.cs`, Tamil strings).
- Current branch: `feature/intro-menu-login-polish` (intro title card, START button, cinematic launch flow, login polish).

## Repository Layout

- `unity/` — Unity project (scenes in `unity/Assets/_Project/Scenes`, scripts in `unity/Assets/_Project/Scripts`).
- `server/` — multiplayer/cloud-save backend modules.
- `scripts/` — verification & test runners (`verify-game.js`, `run-all-tests.js`, `validate-data.js`, etc.).
- `tools/` — asset/animation/texture validation tools.
- `assets/` — runtime assets (architecture, audio, characters, environment, ...).
- `docs/` — extensive documentation, QA reports, screenshots.
- `reports/` — audit reports (asset, unity).
- `ProjectSettings/`, `Packages/` — Unity project settings.

## Common Commands

```powershell
npm install
npm start                 # run backend (node server.js)
npm test                  # run all tests (scripts/run-all-tests.js)
npm run validate          # verify-game + verify-production + validate-data
npm run verify-game
npm run verify-production
npm run test:data
npm run test:backend
npm run test:cloudsave
npm run assets:validate
npm run animations:validate
npm run textures:validate
```

Unity builds/tests are driven via Unity Editor / batch scripts (`Launch-Game-Unity.ps1`, `maintenance.ps1`).

## Conventions

- Keep changes minimal and focused; do not edit generated Unity Library/ or build artifacts.
- Do not commit secrets; `.env` is gitignored (see `.env.example`).
- Unity scenes are large text files; avoid unnecessary reformatting.
- Localization strings must be kept consistent between English and Tamil.
- Prefab links (e.g., Kannan -> TeaWorker) are managed in `CharacterPrefabCatalog.cs`.
- New Input System calls must be guarded (see recent `fix(ui): guard New Input System calls`).
- Run `npm run validate` and Unity EditMode tests after changes; target 100% pass.

## Notes for Agents

- The working directory for the Unity project is `unity/`.
- Build settings (`unity/ProjectSettings/EditorBuildSettings.asset`) list production gameplay scenes.
- `scratch/` is untracked working area; do not commit.
- Large binary assets live under `docs/screenshots`, `docs/recordings`; avoid modifying.
- When editing C# UI scripts, follow the existing IntroPhase state machine pattern in `CinematicIntroController.cs`.
