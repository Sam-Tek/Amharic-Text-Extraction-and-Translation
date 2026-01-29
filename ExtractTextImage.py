import sys
import subprocess  # (kept intentionally, even if unused)
import time
from pathlib import Path
import pyautogui
import pyperclip


def click_until_visible(image_path):
    """
    Continuously searches for a specific UI element (image) on screen
    and clicks it once detected.

    ⚠ Fragile points / limitations:
    - Fully dependent on GUI automation (screen resolution, DPI, theme).
    - The PNG image must EXACTLY match the UI element on screen.
    - The target window must be visible and focused.
    - No timeout mechanism: the loop runs forever if the image is never found.
    """
    while True:
        try:
            button_location = pyautogui.locateOnScreen(str(image_path), confidence=0.9)
            if button_location:
                pyautogui.click(button_location)
                time.sleep(3)
                break
        except Exception:
            time.sleep(2)
            print("Not found")


def extract_text_from_image(image_filename, output_text_file, images_folder_path):
    """
    GUI-based text extraction workflow for Amharic images using Google Translate.

    ========================= IMPORTANT USER INSTRUCTIONS =========================

    This script DOES NOT perform OCR or translation by itself.

    BEFORE running this script, the user MUST:

    1) Open Google Translate manually in a browser.
    2) Select:
        - Source language: Auto-detect OR Amharic
        - Target language: Amharic
    3) Use Google Translate ONLY for TRANSCRIPTION, not translation.

    WHY THIS IS NECESSARY:
    - Google Translate provides better OCR (image → text) for Amharic letters
      than ChatGPT or other OCR tools.
    - Direct translation from image to another language in Google Translate
      produces poor and unreliable results for Amharic.
    - ChatGPT currently struggles with Amharic OCR (image → text).
    - Therefore, the correct workflow is:

        Image (Amharic letters)
            ↓
        Google Translate (OCR only)
            ↓
        Amharic text (output of THIS script)
            ↓
        Another script using ChatGPT
            ↓
        English or other language translation

    This script automates ONLY the Google Translate OCR step.

    ==============================================================================

    Automated steps performed by this function:
    1) Click "Browse" button to load an image (bouton_parcourir.png)
    2) Navigate to the folder containing images
    3) Select the image file
    4) Click the "Copy" button to copy transcribed Amharic text
    5) Close the Google Translate image dialog
    6) Save the copied Amharic text to a file

    ⚠ Fragile points / limitations:
    - Hotkeys (Ctrl+L, Alt+N) depend on OS, language, and browser.
    - Clipboard is overwritten during execution.
    - UI or Google Translate layout changes will break the script.
    - Timing depends on machine speed and network latency.
    """

    # Step 1: Click the "Browse" button in Google Translate
    click_until_visible('bouton_parcourir.png')
    time.sleep(3)

    # Step 2: Focus address bar and paste the folder path
    pyautogui.hotkey('ctrl', 'l')
    pyperclip.copy(str(images_folder_path))
    pyautogui.hotkey('ctrl', 'v')
    pyautogui.press('enter')
    time.sleep(1)

    # Step 3: Focus filename field and select the image
    pyautogui.hotkey('alt', 'n')  # OS / app dependent
    pyperclip.copy(str(image_filename))
    pyautogui.hotkey('ctrl', 'v')
    pyautogui.press('enter')
    time.sleep(1)

    # Step 4: Click "Copy" to copy the OCR result (Amharic text)
    click_until_visible('bouton_copier.png')
    time.sleep(1)
    extracted_text = pyperclip.paste()

    # Step 5: Close the image dialog
    click_until_visible('bouton_close.png')

    # Step 6: Save extracted Amharic text to output file
    with open(output_text_file, "w", encoding="utf-8") as f:
        f.write(extracted_text)

    return extracted_text


if __name__ == "__main__":

    # ============================
    # COMMAND-LINE MODE
    # ============================
    if len(sys.argv) == 4:
        input_image_name = sys.argv[1]
        output_txt_path = sys.argv[2]
        images_folder_name = sys.argv[3]

    # ============================
    # INTERACTIVE MODE
    # ============================
    else:
        print("Usage : python extract_text_image.py image.jpg output.txt folder_of_images")
        input_image_name = input("Path of image to process: ").strip()
        output_txt_path = input("Path of output text file: ").strip()
        images_folder_name = input("Folder name: ").strip()

    # Resolve paths relative to script location
    script_dir = Path(__file__).resolve().parent
    image_path = script_dir / str(images_folder_name) / input_image_name

    # Validate image existence
    if not Path(image_path).exists():
        print(f"❌ Image file does not exist: {input_image_name}")
        sys.exit(1)

    # Run OCR extraction (Amharic transcription only)
    extract_text_from_image(
        input_image_name,
        output_txt_path,
        str(script_dir / str(images_folder_name))
    )

    print("✅ Amharic transcription completed successfully.")
