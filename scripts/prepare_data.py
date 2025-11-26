#!/usr/bin/env python3
"""Utility helpers for maintaining the Crime Reports dataset locally."""

from __future__ import annotations

import argparse
import pathlib
import sys
import zipfile
from typing import Optional

import pandas as pd
import requests

RAW_CSV = pathlib.Path("data/raw/Crime_Reports.csv")
PARQUET_PATH = pathlib.Path("data/raw/crime_reports.parquet")
ZIP_PATH = pathlib.Path("data/raw/crime_reports.zip")


def download_file(url: str, destination: pathlib.Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with requests.get(url, stream=True, timeout=60) as response:
        response.raise_for_status()
        with destination.open("wb") as fh:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    fh.write(chunk)


def convert_to_parquet(source: pathlib.Path, target: pathlib.Path) -> None:
    df = pd.read_csv(source)
    target.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(target, compression="snappy")


def zip_file(source: pathlib.Path, target: pathlib.Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.write(source, arcname=source.name)


def parse_args(argv: Optional[list[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--download-url",
        help="Optional URL to fetch Crime_Reports.csv if it is not already present.",
    )
    parser.add_argument(
        "--skip-parquet",
        action="store_true",
        help="Skip converting the CSV to a Parquet file.",
    )
    parser.add_argument(
        "--skip-zip",
        action="store_true",
        help="Skip zipping the CSV for archival.",
    )
    return parser.parse_args(argv)


def main(argv: Optional[list[str]] = None) -> int:
    args = parse_args(argv)

    if not RAW_CSV.exists():
        if not args.download_url:
            print(
                "Crime_Reports.csv is missing. Provide --download-url or place the file in data/raw/.",
                file=sys.stderr,
            )
            return 1
        print(f"Downloading dataset from {args.download_url} ...")
        download_file(args.download_url, RAW_CSV)
        print(f"Saved dataset to {RAW_CSV}")

    if not args.skip_parquet:
        print(f"Converting {RAW_CSV} -> {PARQUET_PATH}")
        convert_to_parquet(RAW_CSV, PARQUET_PATH)

    if not args.skip_zip:
        print(f"Zipping {RAW_CSV} -> {ZIP_PATH}")
        zip_file(RAW_CSV, ZIP_PATH)

    print("Data preparation complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
