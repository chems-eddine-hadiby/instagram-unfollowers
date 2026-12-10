#!/usr/bin/env python3
"""Compare Instagram following/follower username lists without logging in."""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

USERNAME_RE = re.compile(r"^[A-Za-z0-9._]{1,30}$")


def normalize_username(value: str) -> str | None:
    value = value.strip()
    if not value or value.startswith("#"):
        return None
    if "instagram.com" in value.lower():
        parsed = urlparse(value if "://" in value else "https://" + value)
        parts = [part for part in parsed.path.split("/") if part]
        if not parts:
            return None
        value = parts[0]
    value = value.strip().lstrip("@").strip().rstrip("/")
    if not USERNAME_RE.fullmatch(value):
        raise ValueError(f"Invalid Instagram username entry: {value!r}")
    return value.lower()


def read_usernames(path: Path) -> set[str]:
    if not path.is_file():
        raise FileNotFoundError(f"Input list not found: {path}")
    usernames: set[str] = set()
    with path.open("r", encoding="utf-8-sig") as handle:
        for line_number, line in enumerate(handle, start=1):
            try:
                username = normalize_username(line)
            except ValueError as exc:
                raise ValueError(f"{path}:{line_number}: {exc}") from exc
            if username:
                usernames.add(username)
    return usernames


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Find accounts in your following list that are absent from your followers list."
    )
    parser.add_argument("--following", type=Path, default=Path("data/following.txt"))
    parser.add_argument("--followers", type=Path, default=Path("data/followers.txt"))
    parser.add_argument("--output", type=Path, default=Path("unfollowers.csv"))
    parser.add_argument("--username", default="", help="Optional account label for the report.")
    args = parser.parse_args()

    try:
        following = read_usernames(args.following)
        followers = read_usernames(args.followers)
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    result = sorted(following - followers)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["username", "profile_url"])
        writer.writerows(
            (name, f"https://www.instagram.com/{name}/") for name in result
        )

    print(f"Account label: {args.username or '(not provided)'}")
    print(f"Following list: {len(following)} unique usernames")
    print(f"Followers list: {len(followers)} unique usernames")
    print(f"Not following back: {len(result)}")
    print(f"CSV report: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
