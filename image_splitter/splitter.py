"""Core image splitting logic."""

from pathlib import Path
from typing import List

from PIL import Image

from .exceptions import (
    InputFileError,
    InvalidImageError,
    ImageDimensionError,
    OutputDirectoryError,
)


def split_image(image_path: str, output_dir: str, rows: int = 4, cols: int = 4, verbose: bool = False) -> List[Path]:
    """
    Split an image into a grid of pieces.

    Args:
        image_path: Path to the input image
        output_dir: Directory to save output pieces
        rows: Number of rows in the grid (default: 4)
        cols: Number of columns in the grid (default: 4)
        verbose: If True, print progress messages

    Returns:
        List of paths to the created image pieces

    Raises:
        InputFileError: If input file doesn't exist
        InvalidImageError: If file is not a valid image
        ImageDimensionError: If image is smaller than rows x cols pixels
        OutputDirectoryError: If output directory cannot be created
    """
    # Resolve paths to detect traversal attempts
    input_path = Path(image_path).resolve()
    output_path = Path(output_dir).resolve()

    # Validate input file exists (after resolve)
    if not input_path.exists():
        raise InputFileError(f"File not found: {image_path}")

    if not input_path.is_file():
        raise InputFileError(f"Not a regular file: {image_path}")

    # Try to open image
    try:
        img = Image.open(input_path)
    except Exception as e:
        raise InvalidImageError(f"Cannot open image: {image_path} - {e}")

    # Validate dimensions
    width, height = img.size
    if width < cols or height < rows:
        raise ImageDimensionError(
            f"Image too small ({width}x{height}). Minimum size is {cols}x{rows} pixels."
        )

    # Create output directory
    try:
        output_path.mkdir(parents=True, exist_ok=True)
    except Exception as e:
        raise OutputDirectoryError(f"Cannot create output directory: {output_dir} - {e}")

    # Calculate cell dimensions (floor division)
    cell_width = width // cols
    cell_height = height // rows

    if verbose:
        print(f"Image size: {width}x{height}")
        print(f"Cell size: {cell_width}x{cell_height}")

    # Get file extension from original
    ext = input_path.suffix.lower()
    if not ext:
        ext = ".png"

    # Split into pieces (row-major order)
    output_paths = []
    piece_num = 1

    for row in range(rows):
        for col in range(cols):
            left = col * cell_width
            top = row * cell_height
            right = left + cell_width
            bottom = top + cell_height

            # Crop the piece
            piece = img.crop((left, top, right, bottom))

            # Save with sequential numbering
            piece_path = output_path / f"{piece_num}{ext}"
            piece.save(piece_path)

            if verbose:
                print(f"Saved: {piece_path}")

            output_paths.append(piece_path)
            piece_num += 1

    return output_paths
