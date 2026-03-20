"""Entry point for image_splitter package."""

import sys

from .cli import parse_args
from .splitter import split_image
from .exceptions import ImageSplitterError


def main() -> int:
    """
    Main entry point for the image splitter CLI.

    Returns:
        Exit code (0 for success, non-zero for errors)
    """
    try:
        args = parse_args()

        output_paths = split_image(
            image_path=args.image,
            output_dir=args.output,
            rows=args.rows,
            cols=args.cols,
            verbose=args.verbose
        )

        print(f"Done! {len(output_paths)} pieces saved to {args.output}/")
        return 0

    except ImageSplitterError as e:
        print(f"Error: {e}", file=sys.stderr)
        return e.exit_code
    except KeyboardInterrupt:
        print("\nCancelled by user.", file=sys.stderr)
        return 130
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
