"""Set up the optional Scout publishing credential on Linux or WSL."""

import argparse
from contextlib import closing
import getpass
import http.client
import json
import os
from pathlib import Path
import re
import stat
import sys
import tempfile
import warnings


def verify(token):
    if not re.fullmatch(r"ghp_[A-Za-z0-9]+", token):
        sys.exit("Expected a GitHub classic PAT for public upstream contributions.")
    with closing(http.client.HTTPSConnection("api.github.com", timeout=15)) as github:
        github.request("GET", "/user", headers={
            "Authorization": f"Bearer {token}",
            "User-Agent": "pixie-scout-enrollment",
        })
        response = github.getresponse()
        if response.status != 200:
            sys.exit(f"GitHub identity check failed (HTTP {response.status}).")
        if json.load(response).get("login") != "pixie-scout":
            sys.exit("Wrong account. Generate the token as @pixie-scout.")
        if response.getheader("X-OAuth-Scopes", "").strip() != "public_repo":
            sys.exit("Expected exactly public_repo. Check the classic token scopes.")
        expiry = response.getheader("GitHub-Authentication-Token-Expiration", "unknown")
        print(f"Verified @pixie-scout | scope: public_repo | expiry: {expiry}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runner", help="Scout runner ID, e.g. kilo-wsl-desktop")
    parser.add_argument("--check", action="store_true", help="verify without saving")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", args.runner):
        parser.error("Invalid runner ID")

    directory = Path.home() / ".config" / "pixie-scout"
    path = directory / f"{args.runner}.token"
    if not args.check:
        directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    info = directory.lstat()
    if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o022:
        sys.exit("Use a Scout directory owned by you and not writable by others.")

    if args.check:
        info = path.lstat()
        if not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o077:
            sys.exit("Expected a regular owner-only token file owned by you.")
        verify(path.read_text().strip())
    else:
        if not sys.stdin.isatty():
            sys.exit("Run setup in an interactive terminal.")
        print("As @pixie-scout, visit https://github.com/settings/tokens/new")
        print(f"Name: pixie-scout-{args.runner}. Set an expiry and select only public_repo.")
        warnings.simplefilter("error", getpass.GetPassWarning)
        token = getpass.getpass("Classic token (hidden): ")
        verify(token)
        action = "Replace existing" if path.exists() else "Save"
        if input(f"{action} plaintext credential at {path} (0600)? [y/N] ").lower() != "y":
            sys.exit("Cancelled. No credential saved.")
        with tempfile.NamedTemporaryFile(dir=directory, mode="w", delete=False) as tmp:
            try:
                tmp.write(token + "\n")
                tmp.flush()
                os.replace(tmp.name, path)
            finally:
                Path(tmp.name).unlink(missing_ok=True)

    print(f"Credential reference: {path}")
    print("No write access tested. Publishing still requires an approved runner profile.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, http.client.HTTPException, ValueError, getpass.GetPassWarning):
        sys.exit("Enrollment failed. Check terminal, permissions and GitHub connectivity.")
    except (KeyboardInterrupt, EOFError):
        sys.exit("Cancelled.")
