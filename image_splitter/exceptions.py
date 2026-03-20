"""Custom exceptions for image splitter."""


class ImageSplitterError(Exception):
    """Base exception for image splitter."""
    exit_code = 1


class InputFileError(ImageSplitterError):
    """Input file does not exist or is not accessible."""
    exit_code = 1


class InvalidImageError(ImageSplitterError):
    """File is not a valid or supported image format."""
    exit_code = 2


class OutputDirectoryError(ImageSplitterError):
    """Cannot create or write to output directory."""
    exit_code = 3


class PermissionError(ImageSplitterError):
    """Permission denied when writing output files."""
    exit_code = 4


class ImageDimensionError(ImageSplitterError):
    """Image dimensions are too small (less than 4x4 pixels)."""
    exit_code = 5
