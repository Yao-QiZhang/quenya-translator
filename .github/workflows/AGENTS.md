Instructions for AI coding agents working in this directory.

## Purpose

These GitHub Actions jobs exercise the release on native Windows.

## Structure

`windows-release.yml` dispatches one Windows job for each shell.

## Sources of Truth

The release tag, asset filename and expected digest identify the exact download. The shared test cases live in `../verify_cli_release.py`.

## Editing Rules

Keep workflow permissions read-only and use the published ZIP for acceptance.

## Commands

Run `gh workflow run windows-release.yml --ref main` to start the jobs.

## Verification

Read the cmd, Windows PowerShell and PowerShell 7 job logs. Each job records its interpreter, package digest, translations and exit codes.

## Completion Criteria

A passing Windows result requires a completed job for the shell in question.
