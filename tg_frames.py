
import re
import time
import tkinter as tk
from tkinter import filedialog, messagebox

import pyautogui
import pyperclip

# =========================
# CONFIGURATION
# =========================

FPS = 30
FRAME_INTERVAL = 1 / FPS # fps multiplier basically

TEXT_FIELD_X = 553 # coordinates of the text field
TEXT_FIELD_Y = 1388 # coordinates of the text field

START_DELAY = 5

pyautogui.FAILSAFE = True # dont touch this


# =========================
# FILE SELECTION
# =========================

def choose_file():
    root = tk.Tk()
    root.withdraw()

    path = filedialog.askopenfilename(
        title="Select your frames TXT file",
        filetypes=[
            ("Text files", "*.txt"),
            ("All files", "*.*")
        ]
    )

    root.destroy()
    return path


# =========================
# FRAME EXTRACTION
# =========================

def get_frames(path):
    with open(path, "r", encoding="utf-8-sig") as file:
        content = file.read()

    # Extract complete blocks INCLUDING triple backticks.
    frames = re.findall(r"```[\s\S]*?```", content)

    return frames


# =========================
# MAIN PROGRAM
# =========================

def main():

    print("       Bad Apple!!, but in Telegram + only dots and stars.")

    path = choose_file()

    if not path:
        print("No file selected.")
        return

    frames = get_frames(path)

    if not frames:
        print("No frames found!")
        input("Press Enter to exit...")
        return

    print(f"\nFound {len(frames)} frames.")
    print(f"Target FPS: {FPS}")
    print(f"Frame interval: {FRAME_INTERVAL * 1000:.2f} ms")

    print("\nFirst frame preview:")
    print("--------------------")
    print(frames[0][:300])
    print("--------------------")

    confirmation = input(
        "\nSend these frames to Telegram? (y/n): "
    )

    if confirmation.lower() != "y":
        print("Cancelled.")
        return

    print(f"\nStarting in {START_DELAY} seconds...")
    print("switch to telegram.")
    print("Emergency stop: move mouse to top-left corner.")
    print("================================")

    time.sleep(START_DELAY)

    pyautogui.click(TEXT_FIELD_X, TEXT_FIELD_Y)

    start_time = time.perf_counter()
    sent = 0

    try:
        for index, frame in enumerate(frames):

            target_time = start_time + index * FRAME_INTERVAL

            # Wait until the scheduled frame time.
            while True:
                remaining = target_time - time.perf_counter()

                if remaining <= 0:
                    break

                time.sleep(min(remaining, 0.001))

            # Copy the complete frame.
            pyperclip.copy(frame)

            # Paste and send as a separate message.
            pyautogui.hotkey("ctrl", "v")
            pyautogui.press("enter")

            sent += 1

            print(
                f"\rSent: {sent}/{len(frames)}",
                end="",
                flush=True
            )

    except KeyboardInterrupt:
        print("\n\nStopped by user.")

    except pyautogui.FailSafeException:
        print("\n\nEmergency stop activated.")

    finally:
        print(f"\n\nFinished. Sent {sent}/{len(frames)} frames.")
        input("Press Enter to close...")


if __name__ == "__main__":
    main()
