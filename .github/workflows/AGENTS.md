Instructions for AI coding agents working in this directory.

## Purpose

These GitHub Actions jobs exercise released downloads on Windows, Linux and Apple Silicon.

## Structure

`windows-release.yml` dispatches one Windows job for each shell.
`linux-macos-release.yml` tests the Linux CLI ZIP and the app in the macOS DMG.

## Sources of Truth

The release tag, asset filename and expected digest identify the exact download. The shared test cases live in `../verify_cli_release.py`.

## Editing Rules

Keep workflow permissions read-only and check each downloaded release asset against its pinned SHA-256.

## Commands

Run `gh workflow run windows-release.yml --ref main` to start the jobs.
Run `gh workflow run linux-macos-release.yml --ref main` for the Linux and Apple Silicon jobs. The `macos_image` input selects macOS 26 or 15.

## Verification

Read the cmd, Windows PowerShell and PowerShell 7 job logs. Each job records its interpreter, package digest, translations and exit codes.
The Linux job exercises the POSIX launcher. The Apple Silicon job checks both readings in the running app's window.

## Completion Criteria

A passing Windows result requires a completed job for the shell in question.
