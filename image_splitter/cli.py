"""Command-line interface for image splitter."""

import argparse
from pathlib import Path


def parse_args(args=None) -> argparse.Namespace:
    """
    Parse command-line arguments.

    Args:
        args: Optional list of arguments (for testing)

    Returns:
        Parsed arguments namespace
    """
    parser = argparse.ArgumentParser(
        prog="image_splitter",
        description="Split an image into a configurable grid",
        epilog="Example: python -m image_splitter photo.jpg -o ./output/ -r 4 -c 4"
    )

    parser.add_argument(
        "image",
        type=str,
        help="Path to the input image file"
    )

    parser.add_argument(
        "-o", "--output",
        type=str,
        default=None,
        help="Output directory (default: ./output/ relative to input image)"
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Print detailed progress messages"
    )

    parser.add_argument(
        "-r", "--rows",
        type=int,
        default=4,
        help="Number of rows in the grid (default: 4)"
    )

    parser.add_argument(
        "-c", "--cols",
        type=int,
        default=4,
        help="Number of columns in the grid (default: 4)"
    )

    parsed = parser.parse_args(args)

    # Set default output directory relative to input image
    if parsed.output is None:
        input_path = Path(parsed.image)
        parsed.output = str(input_path.parent / "output")

    return parsed
