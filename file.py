#!/usr/bin/env python3
"""
example.py
A minimal project skeleton demonstrating where to plug in your logic.
"""

import argparse
import json
import logging
import sys
from pathlib import Path
from typing import Any, Dict

# -----------------------------
# 1. Configuration placeholder
# -----------------------------
DEFAULT_CONFIG: Dict[str, Any] = {
    "verbose": False,
    "output_dir": "./output",
    # TODO: add your own config keys here
}

def load_config(path: Path) -> Dict[str, Any]:
    """Load JSON configuration, fall back to DEFAULT_CONFIG."""
    if path.is_file():
        with path.open() as fh:
            return json.load(fh)
    return DEFAULT_CONFIG

# -----------------------------
# 2. Logging setup
# -----------------------------
def setup_logging(verbose: bool) -> None:
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%H:%M:%S",
    )

# -----------------------------
# 3. Utility function stub
# -----------------------------
def process_data(data: Any) -> Any:
    """
    Transform input data into the desired output.
    TODO: implement your processing logic here.
    """
    # TODO: replace with real logic
    return data

# -----------------------------
# 4. Main entry point
# -----------------------------
def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Example project skeleton")
    parser.add_argument(
        "-c", "--config", type=Path, help="JSON config file"
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true", help="Enable debug logging"
    )
    parser.add_argument(
        "input_file", type=Path, help="Input file to process"
    )
    args = parser.parse_args(argv)

    cfg = load_config(args.config or Path("config.json"))
    cfg["verbose"] = args.verbose or cfg.get("verbose", False)
    setup_logging(cfg["verbose"])

    if not args.input_file.exists():
        logging.error("Input file %s not found", args.input_file)
        sys.exit(1)

    logging.info("Starting processing for %s", args.input_file)

    # TODO: load your data here
    data = args.input_file.read_text()

    result = process_data(data)

    # Ensure output directory exists
    out_dir = Path(cfg["output_dir"])
    out_dir.mkdir(parents=True, exist_ok=True)

    # TODO: write your results here
    out_file = out_dir / (args.input_file.stem + "_out.txt")
    out_file.write_text(str(result))

    logging.info("Results saved to %s", out_file)

if __name__ == "__main__":
    main()
