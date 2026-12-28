# yt-meta-check

A small command-line tool that checks YouTube video titles, descriptions and tags
against length limits before you upload. Needs Python 3, no dependencies.

## Usage

    python yt_meta_check.py "My video title" -d "Description" -t "football,highlights"

The exit code is 0 when all checks pass and 1 when there are warnings.
