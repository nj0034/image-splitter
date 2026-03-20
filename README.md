# Image Splitter

A simple, efficient command-line tool to split images into a 4x4 grid (16 equal pieces) with sequential numbering.

## Overview

Image Splitter divides any image into 16 equal-sized pieces arranged in row-major order (left-to-right, top-to-bottom). Perfect for batch processing, tiling applications, or preparing images for grid-based workflows.

## Requirements

- **Python**: 3.9 or higher
- **Pillow**: 10.0.0 or higher (image processing library)

## Installation

1. Clone or download the project
2. Install dependencies:
```bash
pip install -r requirements.txt
```

That's it! You're ready to use image-splitter.

## Quick Start

### Basic Usage

Split an image using default output directory (`./output/` relative to the input):

```bash
python -m image_splitter photo.jpg
```

This creates 16 numbered files: `1.jpg`, `2.jpg`, ... `16.jpg` in the `output/` directory.

### Custom Output Directory

Specify a custom output location:

```bash
python -m image_splitter photo.jpg -o /path/to/output/
```

### Verbose Mode

See detailed progress information:

```bash
python -m image_splitter photo.jpg -v
```

Output example:
```
Image size: 1920x1080
Cell size: 480x270
Saved: ./output/1.png
Saved: ./output/2.png
...
Done! 16 pieces saved to ./output/
```

## Grid Layout

Images are split into a 4x4 grid with pieces numbered 1-16 in row-major order:

```
┌─────┬─────┬─────┬─────┐
│  1  │  2  │  3  │  4  │
├─────┼─────┼─────┼─────┤
│  5  │  6  │  7  │  8  │
├─────┼─────┼─────┼─────┤
│  9  │ 10  │ 11  │ 12  │
├─────┼─────┼─────┼─────┤
│ 13  │ 14  │ 15  │ 16  │
└─────┴─────┴─────┴─────┘
```

**Numbering**: Left-to-right, top-to-bottom. Piece 1 is the top-left corner; piece 16 is the bottom-right corner.

## Features

- **Automatic file format preservation**: Output pieces use the same format as the input image (JPG, PNG, etc.)
- **Flexible output directory**: Specify where to save pieces, or use default location
- **Progress reporting**: Optional verbose mode shows processing details
- **Robust error handling**: Clear error messages with specific exit codes
- **Minimal dependencies**: Only requires Pillow for image operations

## Error Codes

When an error occurs, the tool exits with a specific code to help troubleshooting:

| Exit Code | Error Type | Cause | Solution |
|-----------|-----------|-------|----------|
| 1 | InputFileError | Input file not found or not accessible | Verify the input image path exists and is readable |
| 2 | InvalidImageError | File is not a valid/supported image format | Use a standard image format (JPG, PNG, BMP, GIF, etc.) |
| 3 | OutputDirectoryError | Cannot create or write to output directory | Check directory permissions or specify a writable path |
| 4 | PermissionError | Permission denied when writing files | Ensure write permissions for the output directory |
| 5 | ImageDimensionError | Image smaller than 4x4 pixels | Use an image with dimensions at least 4x4 pixels |
| 130 | KeyboardInterrupt | User cancelled the operation (Ctrl+C) | Operation was interrupted by user |

## Usage Examples

### Example 1: Basic splitting with default output
```bash
$ python -m image_splitter vacation.jpg
Done! 16 pieces saved to ./output/
```

### Example 2: Custom output directory with verbose mode
```bash
$ python -m image_splitter photo.png -o ./tiles/ -v
Image size: 800x600
Cell size: 200x150
Saved: ./tiles/1.png
Saved: ./tiles/2.png
...
Saved: ./tiles/16.png
Done! 16 pieces saved to ./tiles/
```

### Example 3: Using an absolute path
```bash
$ python -m image_splitter /Users/john/Pictures/landscape.jpg -o /tmp/grid/
Done! 16 pieces saved to /tmp/grid/
```

## API Usage (Python)

You can also use image-splitter as a library:

```python
from image_splitter import split_image

# Split an image
output_paths = split_image(
    image_path="photo.jpg",
    output_dir="./output/",
    verbose=True
)

# output_paths is a list of Path objects to the created pieces
print(f"Created {len(output_paths)} pieces")
```

## Troubleshooting

**"File not found" error (Exit 1)**
- Double-check the input image path
- Use absolute paths if relative paths don't work

**"Cannot open image" error (Exit 2)**
- Verify the file is a valid image (try opening it in an image viewer)
- Check that the file isn't corrupted
- Ensure Pillow supports the format

**"Image too small" error (Exit 5)**
- The image must be at least 4x4 pixels
- Recommended minimum for useful splits: 400x400 pixels (25x25 per cell)

**"Cannot create output directory" error (Exit 3)**
- Verify you have write permissions in the target location
- Try using an absolute path instead of relative
- Check available disk space

## Performance Notes

- Small images (< 1000x1000): < 100ms
- Medium images (1000x3000): < 500ms
- Large images (4000x4000+): depends on file I/O and disk speed

Processing time is primarily limited by disk write operations, not image processing.

## Supported Formats

Image Splitter works with any format Pillow supports, including:
- JPEG (.jpg, .jpeg)
- PNG (.png)
- BMP (.bmp)
- GIF (.gif)
- TIFF (.tiff, .tif)
- And many others

Output pieces are saved in the original format.

## Contributing

Found a bug? Have a feature request? Contributions are welcome!

## License

See LICENSE file for details.
