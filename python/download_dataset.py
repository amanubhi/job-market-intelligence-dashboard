#!/usr/bin/env python3

import argparse
import sys
from pathlib import Path
from urllib.request import urlopen


DEFAULT_URL = "https://huggingface.co/datasets/lukebarousse/data_jobs/resolve/main/data_jobs.csv"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Download Luke Barousse's data_jobs CSV."
    )
    parser.add_argument(
        "--url",
        default=DEFAULT_URL,
        help="Direct dataset URL. Defaults to the Hugging Face CSV.",
    )
    parser.add_argument(
        "--out",
        default="data/raw/data_jobs.csv",
        help="Destination path for the downloaded CSV.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    output_path = Path(args.out)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        with urlopen(args.url) as response:
            payload = response.read()
    except Exception as exc:  # pragma: no cover
        print(f"Download failed: {exc}", file=sys.stderr)
        return 1

    output_path.write_bytes(payload)
    print(f"Downloaded {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
