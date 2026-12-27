
import argparse
from pathlib import Path
from PIL import Image

EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif"}


def convert_image(path, width=70, threshold=120, invert=False):
    image = Image.open(path).convert("RGB")

    # Preserve aspect ratio with terminal character correction
    height = max(
        1,
        round(width * image.height / image.width * 0.5)
    )

    image = image.resize((width, height))

    lines = []

    for y in range(height):
        line = ""

        for x in range(width):
            r, g, b = image.getpixel((x, y))

            brightness = (
                0.2126 * r +
                0.7152 * g +
                0.0722 * b
            )

            if invert:
                brightness = 255 - brightness

            if brightness < threshold:
                line += "*"
            else:
                line += "."

        lines.append(line)

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Convert bulk images into dot art."
    )

    parser.add_argument(
        "images",
        nargs="*",
        default=["."],
        help="Image files or folders (defaults to current folder)"
    )

    parser.add_argument(
        "-o", "--output",
        default="dotart.txt",
        help="Output text file (default: dotart.txt)"
    )

    parser.add_argument(
        "-w", "--width",
        type=int,
        default=70,
        help="Output width (default: 70)"
    )

    parser.add_argument(
        "-t", "--threshold",
        type=int,
        default=120,
        help="Dark pixel threshold (default: 120)"
    )

    parser.add_argument(
        "--invert",
        action="store_true",
        help="Invert image brightness"
    )

    args = parser.parse_args()

    if args.width < 1:
        parser.error("Width must be at least 1.")

    if not 0 <= args.threshold <= 255:
        parser.error("Threshold must be between 0 and 255.")

    image_files = []

    # Collect images from files and folders
    for item in (args.images or ["."]):
        path = Path(item)

        if path.is_dir():
            image_files.extend(
                sorted(
                    p for p in path.iterdir()
                    if p.suffix.lower() in EXTENSIONS
                )
            )

        elif path.is_file() and path.suffix.lower() in EXTENSIONS:
            image_files.append(path)

        else:
            print(f"Skipping: {path}")

    # Remove duplicate paths
    image_files = list(dict.fromkeys(image_files))

    if not image_files:
        print("No images found.")
        return

    results = []

    # Convert images
    for index, image_path in enumerate(image_files, 1):
        try:
            print(
                f"[{index}/{len(image_files)}] "
                f"Processing {image_path}"
            )

            art = convert_image(
                image_path,
                width=args.width,
                threshold=args.threshold,
                invert=args.invert
            )

            # Wrap each image in triple backticks
            results.append(f"```\n{art}\n```")

        except Exception as error:
            print(f"Error processing {image_path}: {error}")

    if not results:
        print("No images were successfully converted.")
        return

    # Export everything into one TXT file
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    output_path.write_text(
        "\n\n".join(results),
        encoding="utf-8"
    )

    print("\nConversion complete!")
    print(f"Images converted: {len(results)}")
    print(f"Output file: {output_path.resolve()}")


if __name__ == "__main__":
    main()
