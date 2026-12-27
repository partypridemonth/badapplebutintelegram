# badapplebutintelegram
tools i used to do it (ai made)

# dotart.py usage
# DotArt

**DotArt** is a simple Python CLI tool that converts images into text-based dot art using `.` and `*` characters.

It supports bulk image conversion, adjustable output width, brightness thresholds, and exporting multiple images into a single `.txt` file.

## Features

- Convert multiple images at once.
- Automatically detect images in the current folder.
- Supports PNG, JPG, JPEG, WEBP, BMP, and GIF.
- Preserve image aspect ratio with terminal character correction.
- Customize output width and brightness threshold.
- Invert image brightness.
- Export all converted images into one TXT file.
- Wrap each image in Markdown code fences.

## Installation

### 1. Install Python

Make sure Python 3 is installed.

### 2. Install dependencies

```bash
pip install pillow
```

### 3. Download DotArt

Place `dotart.py` in your desired folder.

## Usage

Run DotArt from your terminal:

```bash
python dotart.py
```

By default, DotArt searches for supported images in the current directory and saves the result as `dotart.txt`.

### Basic examples

Convert all images in the current folder:

```bash
python dotart.py
```

Convert images with a custom width:

```bash
python dotart.py -w 100
```

Convert images with a custom brightness threshold:

```bash
python dotart.py -t 150
```

Convert images with custom width and threshold:

```bash
python dotart.py -w 100 -t 150
```

Convert images from another folder:

```bash
python dotart.py ./images/
```

Convert individual images:

```bash
python dotart.py image1.png image2.jpg
```

Invert brightness:

```bash
python dotart.py --invert
```

Choose a custom output filename:

```bash
python dotart.py -o artwork.txt
```

## Arguments

| Argument | Description | Default |
|---|---|---|
| `images` | Image files or folders to process | Current folder |
| `-w`, `--width` | Output width in characters | `70` |
| `-t`, `--threshold` | Brightness threshold (0–255) | `120` |
| `-o`, `--output` | Output TXT filename | `dotart.txt` |
| `--invert` | Invert image brightness | Disabled |
| `-h`, `--help` | Display help information | — |

## How It Works

DotArt analyzes the brightness of each pixel and converts it into a character.

| Pixel brightness | Character |
|---|---|
| Dark pixels | `*` |
| Bright pixels | `.` |

### Brightness threshold

The threshold determines which pixels are considered dark.

- Lower threshold: fewer pixels become `*`.
- Higher threshold: more pixels become `*`.

The brightness scale ranges from `0` (black) to `255` (white).

### Output example

```text
```
....................
........****........
......********......
.....**********.....
......********......
........****........
....................
```

```
....................
......********......
....************....
...**************...
....************....
......********......
....................
```
```

Each image is wrapped in triple backticks and separated by a blank line.

## Output

By default, the generated file is:

```text
dotart.txt
```

All successfully converted images are combined into this single file.

## Supported Formats

- PNG
- JPG / JPEG
- WEBP
- BMP
- GIF

**Note:** GIF images are converted using their first frame.

# tg_frames.py usage
## How to use

1. Open **Telegram Desktop**.
2. Navigate to any chat where you are able to send messages.
3. Open Command Prompt in the folder containing the script.
4. Run:

```cmd
py tg_frames.py
```

6. A File Explorer window will appear.
7. Select your TXT file.
8. Check the detected frame count and preview.
9. Type `y` to confirm.
10. Switch to Telegram during the five-second countdown.
11. The script will start pasting and sending frames.

### Important

Keep Telegram Desktop in the foreground while the script is running. The script sends every frame as a separate message.
