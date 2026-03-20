"""Unit tests for image splitter."""

import tempfile
from pathlib import Path

import pytest
from PIL import Image

from image_splitter.splitter import split_image
from image_splitter.exceptions import (
    InputFileError,
    InvalidImageError,
    ImageDimensionError,
)


class TestSplitImage:
    """Tests for split_image function."""

    def test_split_square_image(self, tmp_path):
        """Test splitting a square image into 16 pieces."""
        # Create a 100x100 test image
        img = Image.new("RGB", (100, 100), color="red")
        input_path = tmp_path / "test.png"
        img.save(input_path)

        output_dir = tmp_path / "output"
        result = split_image(str(input_path), str(output_dir))

        assert len(result) == 16
        for i in range(1, 17):
            assert (output_dir / f"{i}.png").exists()

    def test_split_rectangular_image(self, tmp_path):
        """Test splitting a rectangular image."""
        # Create a 200x100 test image
        img = Image.new("RGB", (200, 100), color="blue")
        input_path = tmp_path / "test.jpg"
        img.save(input_path)

        output_dir = tmp_path / "output"
        result = split_image(str(input_path), str(output_dir))

        assert len(result) == 16
        # Each piece should be 50x25 pixels
        piece = Image.open(output_dir / "1.jpg")
        assert piece.size == (50, 25)

    def test_preserves_file_format(self, tmp_path):
        """Test that output format matches input format."""
        img = Image.new("RGB", (40, 40), color="green")
        input_path = tmp_path / "test.jpg"
        img.save(input_path)

        output_dir = tmp_path / "output"
        result = split_image(str(input_path), str(output_dir))

        # All outputs should be .jpg
        for path in result:
            assert path.suffix == ".jpg"

    def test_row_major_ordering(self, tmp_path):
        """Test that pieces are numbered in row-major order."""
        # Create image with distinct quadrants
        img = Image.new("RGB", (40, 40))

        output_dir = tmp_path / "output"
        input_path = tmp_path / "test.png"
        img.save(input_path)

        result = split_image(str(input_path), str(output_dir))

        # First row should be 1-4, second row 5-8, etc.
        assert result[0].name == "1.png"
        assert result[4].name == "5.png"
        assert result[15].name == "16.png"

    def test_creates_output_directory(self, tmp_path):
        """Test that output directory is created if it doesn't exist."""
        img = Image.new("RGB", (40, 40))
        input_path = tmp_path / "test.png"
        img.save(input_path)

        output_dir = tmp_path / "nested" / "output" / "dir"
        result = split_image(str(input_path), str(output_dir))

        assert output_dir.exists()
        assert len(result) == 16

    def test_file_not_found_error(self, tmp_path):
        """Test error when input file doesn't exist."""
        with pytest.raises(InputFileError):
            split_image(str(tmp_path / "nonexistent.png"), str(tmp_path / "output"))

    def test_invalid_image_error(self, tmp_path):
        """Test error when file is not a valid image."""
        # Create a text file
        invalid_file = tmp_path / "not_an_image.png"
        invalid_file.write_text("This is not an image")

        with pytest.raises(InvalidImageError):
            split_image(str(invalid_file), str(tmp_path / "output"))

    def test_image_too_small_error(self, tmp_path):
        """Test error when image is smaller than 4x4 pixels."""
        img = Image.new("RGB", (3, 3))
        input_path = tmp_path / "tiny.png"
        img.save(input_path)

        with pytest.raises(ImageDimensionError):
            split_image(str(input_path), str(tmp_path / "output"))

    def test_minimum_valid_size(self, tmp_path):
        """Test that 4x4 image is accepted."""
        img = Image.new("RGB", (4, 4))
        input_path = tmp_path / "minimal.png"
        img.save(input_path)

        output_dir = tmp_path / "output"
        result = split_image(str(input_path), str(output_dir))

        assert len(result) == 16
        # Each piece is 1x1 pixel
        piece = Image.open(result[0])
        assert piece.size == (1, 1)

    def test_floor_division_for_non_divisible(self, tmp_path):
        """Test floor division when dimensions aren't divisible by 4."""
        # 45x45 image: floor(45/4) = 11 per cell
        img = Image.new("RGB", (45, 45))
        input_path = tmp_path / "odd.png"
        img.save(input_path)

        output_dir = tmp_path / "output"
        result = split_image(str(input_path), str(output_dir))

        piece = Image.open(result[0])
        assert piece.size == (11, 11)
