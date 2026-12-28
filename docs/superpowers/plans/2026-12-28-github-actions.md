# GitHub Actions Implementation Plan

**Goal:** Automate calculator tests, linting and Windows executable builds.

**Architecture:** One workflow runs quality and matrix test jobs in parallel. The Windows packaging job runs after both pass and uploads the executable as an artifact.

**Tech Stack:** GitHub Actions, unittest, Ruff, PyInstaller.

## Tasks

- [x] Restore discovery of nested calculator tests and correct imports.
- [x] Add Ruff configuration and run the lint check.
- [x] Add Windows and Ubuntu test matrices for Python 3.10, 3.12 and 3.14, using Xvfb on Linux.
- [x] Add a Windows entry point and package it with Python 3.12 and PyInstaller.
- [x] Document the workflow and artifact download location in the README.
- [x] Verify the full suite, Ruff, YAML parsing and a local Windows build.
- [ ] Confirm the hosted matrix and artifact upload in GitHub Actions after pushing.
