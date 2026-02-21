# Implementation Plan: Validate and Build for Windows

This plan outlines the steps for validating the current TypeTutor codebase and ensuring a stable, Docker-based build for Windows.

---

## Phase 1: Environment Validation and Dockerized Windows Build

- [x] **Task: Verify Python environment and dependencies** 478e1e1
    - [x] Create a Python script to check for all imports in `requirements.txt`
    - [x] Run the script to confirm the `venv` is complete
- [x] **Task: Create Dockerfile for Windows Build** dcee465
    - [x] Create `Dockerfile.win` based on a Windows cross-compilation image (e.g., `cdrx/pyinstaller-windows`)
    - [x] Configure the Dockerfile to include dependencies and resources
- [x] **Task: Execute Windows Build using Docker** 3f21f77
    - [x] Build the Docker image and run it to generate `dist/TypingTutor.exe`
    - [x] Verify the output artifact exists and has a reasonable file size
- [ ] **Task: Conductor - User Manual Verification 'Phase 1: Environment & Build' (Protocol in workflow.md)**

## Phase 2: Functionality Testing and Unit Tests

- [ ] **Task: Automated Testing for `typing_session.py`**
    - [ ] Write unit tests for WPM and accuracy calculations
    - [ ] Verify tests fail (Red)
    - [ ] Implement/Refactor as needed to pass (Green)
- [ ] **Task: Automated Testing for `level_manager.py`**
    - [ ] Write unit tests for random lesson selection and level loading
    - [ ] Verify tests fail (Red)
    - [ ] Implement/Refactor as needed to pass (Green)
- [ ] **Task: Verify >80% coverage for core modules**
    - [ ] Run `pytest-cov` on `typing_session.py` and `level_manager.py`
- [ ] **Task: Manual UI Verification**
    - [ ] Launch `src/main.py`
    - [ ] Verify 5 levels, lesson randomization, and progress saving
- [ ] **Task: Conductor - User Manual Verification 'Phase 2: Functionality' (Protocol in workflow.md)**

## Phase 3: CI/CD Integration and Final Validation

- [ ] **Task: Integrate Dockerized Windows Build into GitHub Actions**
    - [ ] Update `.github/workflows/release.yml` to use `Dockerfile.win` for the Windows build job
    - [ ] Ensure consistent output naming across environments
- [ ] **Task: Validate Standalone Executable on Target OS**
    - [ ] Confirm the EXE loads correctly on a fresh Windows system
- [ ] **Task: Conductor - User Manual Verification 'Phase 3: Integration' (Protocol in workflow.md)**
