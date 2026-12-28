#!/usr/bin/env python3
"""Check a YouTube title, description and tags against length limits."""
import argparse


def check(title, description="", tags=""):
    """Return a list of warnings. An empty list means no problems found."""
    warnings = []
    if not title.strip():
        warnings.append("Title is empty.")
    elif len(title) > 100:
        warnings.append(f"Title is {len(title)} characters (limit 100).")
    elif len(title) > 70:
        warnings.append("Title over 70 characters may be cut off in search.")
    if len(description) > 5000:
        warnings.append(f"Description is {len(description)} characters (limit 5000).")
    tag_list = [t.strip() for t in tags.split(",") if t.strip()]
    # YouTube counts separating commas, and quotes around tags with spaces.
    total = sum(len(t) + (2 if " " in t else 0) for t in tag_list)
    total += max(len(tag_list) - 1, 0)
    if total > 500:
        warnings.append(f"Tags use {total} characters (limit 500).")
    return warnings


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("title")
    p.add_argument("-d", "--description", default="")
    p.add_argument("-t", "--tags", default="", help="comma-separated")
    a = p.parse_args()
    warnings = check(a.title, a.description, a.tags)
    print("\n".join(warnings) if warnings else "All checks passed.")
    return 1 if warnings else 0


if __name__ == "__main__":
    raise SystemExit(main())
