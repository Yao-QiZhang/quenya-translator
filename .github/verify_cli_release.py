"""Run the shipped CLI launchers against the real ZIP using Python 3.10."""

import argparse
import hashlib
import json
import os
import platform
import shutil
import stat
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath
from zipfile import ZipFile


def unpack_cli(archive, destination):
    with ZipFile(archive) as package:
        roots = [PurePosixPath(name).parent for name in package.namelist()
                 if PurePosixPath(name).name == "quenya-translator.pyz"]
        if len(roots) != 1:
            raise ValueError("expected exactly one quenya-translator.pyz in the release ZIP")
        for name in ("quenya-translator.pyz", "quenya-translator", "quenya-translator.cmd", "quenya-translator.ps1"):
            member = package.getinfo(str(roots[0] / name))
            path = destination / name
            path.write_bytes(package.read(member))
            if name == "quenya-translator":
                if not (member.external_attr >> 16) & stat.S_IXUSR:
                    raise ValueError("the ZIP omits the POSIX launcher's execute permission")
                if os.name != "nt":
                    path.chmod(0o755)
    return roots[0].name.removeprefix("quenya-translator-cli-")


def launcher_command(shell, folder):
    if shell in {"cmd", "powershell"} and os.name != "nt":
        raise ValueError(f"{shell} acceptance requires native Windows")
    if shell == "posix":
        if os.name == "nt":
            raise ValueError("POSIX launcher acceptance requires a POSIX host")
        return [str(folder / "quenya-translator")]
    program = {"cmd": "cmd.exe", "powershell": "powershell.exe", "pwsh": "pwsh"}[shell]
    exe = shutil.which(program)
    if not exe:
        raise ValueError(f"the requested shell is missing: {program}")
    if shell == "cmd":
        return [exe, "/d", "/v:off", "/c", "quenya-translator.cmd"]
    return [exe, "-NoLogo", "-NoProfile", "-NonInteractive", "-File", str(folder / "quenya-translator.ps1")]


def check_launcher(shell, folder, workdir, version):
    command = launcher_command(shell, folder)
    env = {key: value for key, value in os.environ.items()
           if key != "PYTHONPATH" and not key.startswith(("QUENYA_", "_QUENYA_"))}
    env.update(PATH=str(folder) + os.pathsep + env.get("PATH", ""),
               PYTHONNOUSERSITE="1", QUENYA_TRANSLATOR_CACHE_DIR=str(workdir / "cache"))

    def run(args, expected_code):
        completed = subprocess.run([*command, *args], cwd=workdir, env=env, capture_output=True)
        if completed.returncode != expected_code:
            raise ValueError(f"{shell} {args} returned {completed.returncode}, expected {expected_code}: "
                             + completed.stderr.decode("utf-8", errors="replace").strip())
        return completed.stdout.decode("utf-8").strip()

    env["QUENYA_PYTHON"] = sys.executable
    cases = (
        ("en", "quenya", "The king speaks.", 0, "candidate", "i aran quetë"),
        ("quenya", "en", "i aran quetë", 0, "candidates", "The king speaks."),
        ("en", "quenya", "You see the king.", 1, "clarification", None),
        ("en", "quenya", "xyzzy", 2, "coverage-gap", None),
    )
    for source, target, text, code, outcome, translation in cases:
        result = json.loads(run(["translate", "--from", source, "--to", target, "--json", "--text", text], code))
        if (result["record_type"], result["source_text"], result["outcome"]) != ("translation-result", text, outcome):
            raise ValueError(f"{shell} returned a different record or outcome for {text!r}")
        candidates = [item["text"] for item in result["candidates"]]
        if translation is not None and translation not in candidates:
            raise ValueError(f"{shell} lost the expected translation {translation!r}")
        if code == 1 and (candidates or not result["clarification_questions"]):
            raise ValueError(f"{shell} lost the clarification question")
        if code == 2 and (candidates or not result["coverage_gaps"]):
            raise ValueError(f"{shell} lost the coverage diagnostic")
        reading = f"{outcome} {translation!r}" if translation is not None else outcome
        print(f"{shell}: {text!r} -> {reading} (exit {code})", flush=True)
    del env["QUENYA_PYTHON"]
    if run(["--version"], 0) != version:
        raise ValueError(f"{shell} automatic Python discovery did not launch release {version}")
    print(f"{shell}: automatic Python discovery launched release {version}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="release ZIP or a directory containing exactly one CLI release ZIP")
    parser.add_argument("--shell", choices=("cmd", "powershell", "pwsh", "posix"), action="append")
    args = parser.parse_args()
    if sys.version_info[:2] != (3, 10):
        parser.error("run this minimum-version check with Python 3.10")
    archive = args.archive.resolve()
    if archive.is_dir():
        matches = list(archive.glob("quenya-translator-cli-*-universal.zip"))
        if len(matches) != 1:
            parser.error("pass one release ZIP or a directory containing exactly one release")
        archive = matches[0]
    shells = args.shell or (["cmd", "powershell"] if os.name == "nt" else ["posix"])
    print(f"{platform.system()} {platform.machine()}, CPython {platform.python_version()}, "
          f"{archive.name}, SHA-256 {hashlib.sha256(archive.read_bytes()).hexdigest()}", flush=True)
    with tempfile.TemporaryDirectory(prefix="Quenya CLI acceptance ") as temp:
        workdir = Path(temp)
        folder = workdir / "portable release"
        folder.mkdir()
        version = unpack_cli(archive, folder)
        for shell in shells:
            check_launcher(shell, folder, workdir, version)


if __name__ == "__main__":
    main()
