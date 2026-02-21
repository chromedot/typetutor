# Track Specification: Validate and Build for Windows

## Overview
This track focuses on ensuring the TypeTutor application is fully functional in its current state and that the build process for Windows (using PyInstaller) is reliable and repeatable. This is a foundational track before introducing new AI-powered features.

## Scope
- Validate the local development environment and all Python dependencies.
- Perform a complete audit of all data and asset files.
- Establish initial unit testing for core business logic (`typing_session.py`, `level_manager.py`) with >80% coverage.
- Perform manual verification of the UI on a Windows environment.
- Execute and validate the Windows build process, resulting in a standalone executable.

## Acceptance Criteria
1.  All Python dependencies listed in `requirements.txt` are correctly installed and importable.
2.  All 25 lessons across 5 levels are present and readable by the application.
3.  Core application logic is covered by unit tests with at least 80% coverage.
4.  The application launches and all levels can be completed successfully.
5.  A standalone `.exe` is generated on Windows that runs without needing the source code or a virtual environment.

## Key Files
- `src/main.py`
- `src/typing_session.py`
- `src/level_manager.py`
- `data/levels/`
- `typing_tutor.spec`
- `build.bat`
