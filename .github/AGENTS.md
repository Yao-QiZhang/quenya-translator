Instructions for AI coding agents working in this directory.

## Purpose

This directory contains the checks for the published Quenya Translator CLI and macOS app.

## Structure

The CLI cases live in `verify_cli_release.py`. The Apple Silicon window checks live in `verify_macos_app.applescript`. Runner configurations live in `workflows/`.

## Sources of Truth

Use the published release asset, its SHA-256 checksum and the expected readings in the verifier.

## Editing Rules

Keep the verifier runnable under Python 3.10 with its standard library.

## Commands

On Windows, run `py -3.10 .github/verify_cli_release.py quenya-translator-cli-0.8.2-universal.zip --shell cmd --shell powershell --shell pwsh` from the repository root.

## Verification

Check forward and reverse translation, clarification, vocabulary gaps and automatic Python discovery using the unpacked launchers.
For the macOS app, check the launched process architecture and read both translations from the window.

## Completion Criteria

Report each shell result with the package digest and a link to the workflow run.
