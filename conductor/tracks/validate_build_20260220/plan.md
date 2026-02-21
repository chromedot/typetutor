# Implementation Plan: Validate and Build for Windows

This plan outlines the steps for validating the current TypeTutor codebase and ensuring a stable build for Windows.

---

## Phase 1: Environment and Dependency Validation

- [ ] **Task: Verify Python environment and dependencies**
    - [ ] Create a Python script to check for all imports in `requirements.txt`
    - [ ] Run the script to confirm the `venv` is complete
- [ ] **Task: Audit project structure and assets**
    - [ ] List all required files in `data/levels` and `assets`
    - [ ] Verify each file is readable by the application logic
- [ ] **Task: Conductor - User Manual Verification 'Phase 1: Environment' (Protocol in workflow.md)**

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

## Phase 3: Windows Build Process

- [ ] **Task: Execute Windows Build**
    - [ ] Run PyInstaller with `typing_tutor.spec`
    - [ ] Verify `dist/TypingTutor.exe` is generated
- [ ] **Task: Validate Standalone Executable**
    - [ ] Run the EXE and verify it loads correctly on a fresh Windows system
- [ ] **Task: Conductor - User Manual Verification 'Phase 3: Build' (Protocol in workflow.md)**
