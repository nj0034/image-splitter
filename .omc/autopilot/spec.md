# Image 4x4 Splitter Tool - Specification

## Requirements Analysis

### Functional Requirements

| Requirement | Description |
|-------------|-------------|
| Input | Accept a single image file |
| Split | Divide image into 4x4 grid (16 pieces) |
| Output naming | Save pieces with filenames 1-16 |
| Project setup | Create a new project folder for implementation |

### Applied Defaults

- Language: Python 3
- Library: Pillow (PIL)
- Interface: CLI script (accepts image path as argument)
- Numbering: Row-major (1-4 top row, 5-8 second row, etc.)
- Output location: `./output/` subfolder next to input image
- Non-divisible dimensions: Floor division
- Output format: Same as input format

---

## Technical Specification

### Tech Stack

| Component | Choice | Rationale |
|-----------|--------|-----------|
| Language | Python 3.9+ | Mature ecosystem for image processing |
| Image Library | Pillow | De-facto standard, simple API |
| CLI Framework | argparse (stdlib) | No external dependencies |

### File Structure

```
/Users/nj/NJProjects/image-splitter/
├── README.md
├── requirements.txt
├── image_splitter/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   ├── splitter.py
│   └── exceptions.py
└── tests/
    ├── __init__.py
    └── test_splitter.py
```

### Grid Numbering (Row-Major)

```
┌────┬────┬────┬────┐
│  1 │  2 │  3 │  4 │
├────┼────┼────┼────┤
│  5 │  6 │  7 │  8 │
├────┼────┼────┼────┤
│  9 │ 10 │ 11 │ 12 │
├────┼────┼────┼────┤
│ 13 │ 14 │ 15 │ 16 │
└────┴────┴────┴────┘
```

### CLI Interface

```bash
python -m image_splitter /path/to/image.png
python -m image_splitter /path/to/image.png --output /custom/output/
python -m image_splitter /path/to/image.png -v
```

### Error Handling

| Exit Code | Meaning |
|-----------|---------|
| 0 | Success |
| 1 | Input file error |
| 2 | Invalid image error |
| 3 | Output directory error |
| 4 | Permission error |
| 5 | Image dimension error |
