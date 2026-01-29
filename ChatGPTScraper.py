import sys
import pyautogui
import time
import subprocess
import pyperclip
import re


class ChatGPTScraper:
    """
    DISCLAIMER / IMPORTANT NOTES FOR USERS:

    This script automates the ChatGPT web interface using PyAutoGUI.
    It DOES NOT use the official OpenAI API.

    ⚠ Known limitations and fragile points:
    - This script is 100% dependent on the graphical user interface (GUI).
    - Screen resolution, UI scaling, OS theme, or browser zoom can break it.
    - Any UI change on ChatGPT's website may cause failures.
    - The 'copy.png' image must EXACTLY match the on-screen Copy button.
    - Firefox must be installed and accessible from the command line.
    - The script assumes Firefox becomes the active window.
    - Timing (sleep delays) is hardware and network dependent.
    - locateOnScreen() can be slow and unreliable on some systems.

    This script is intended for quick automation or prototyping,
    not for production-grade or long-term stable usage.
    """

    def scrape(self, prompt, chat_id="00000000-0000-0000-0000-000000000000"):
        """
        Sends a prompt to an existing ChatGPT conversation and retrieves
        the response by clicking the 'Copy' button on screen.

        :param prompt: Text prompt sent to ChatGPT
        :param chat_id: ChatGPT conversation ID
        :return: Copied response text
        """

        copied_response = ""

        # Step 1: Launch Firefox browser
        # Assumes Firefox is installed and available in PATH
        browser_process = subprocess.Popen(["firefox"])
        time.sleep(3)  # Allow browser startup time

        # Step 2: Open the ChatGPT conversation URL
        pyautogui.hotkey('ctrl', 'l')  # Focus address bar
        pyautogui.write(f'https://chatgpt.com/c/{chat_id}', interval=0.0)
        pyautogui.press('enter')
        time.sleep(7)  # Wait for page load

        # Step 3: Paste the prompt into the input field
        # Clipboard is used to avoid typing issues
        pyperclip.copy(str(prompt))
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(4)

        # Double ENTER to ensure message submission
        pyautogui.press('enter')
        pyautogui.press('enter')

        # Step 4: Wait for ChatGPT to generate a response
        time.sleep(7)

        # Step 5: Look for the "Copy" button on screen
        # This loop will retry until the button is found
        while True:
            try:
                # Arbitrary click and scroll to ensure focus and visibility
                pyautogui.click(x=400, y=500)
                pyautogui.scroll(-1000)
                time.sleep(1)

                # Attempt to locate the copy button image
                copy_button_location = pyautogui.locateOnScreen(
                    'copy.png',
                    confidence=0.9
                )

                if copy_button_location:
                    # Double click for reliability
                    pyautogui.click(copy_button_location)
                    pyautogui.click(copy_button_location)

                    time.sleep(1)
                    copied_response = pyperclip.paste()
                    break

            except Exception:
                # Common causes:
                # - Screen refresh delay
                # - Button not visible yet
                # - Resolution mismatch
                time.sleep(1)
                print("Copy button not found, retrying...")

        # Step 6: Close the browser window
        time.sleep(3)
        pyautogui.hotkey('alt', 'f4')

        return copied_response


if __name__ == "__main__":

    # ============================
    # COMMAND-LINE ARGUMENT MODE
    # ============================
    if len(sys.argv) == 2 or len(sys.argv) == 3:
        user_prompt = sys.argv[1]

        # If the prompt is a .txt file, load its content
        if re.search(r'\.txt$', user_prompt, re.IGNORECASE):
            with open(user_prompt, 'r', encoding='utf-8') as f:
                user_prompt = f.read()

        chat_id = sys.argv[2] if len(sys.argv) > 2 else None

    # ============================
    # INTERACTIVE MODE
    # ============================
    else:
        print('Usage : python ChatGPTScraper.py "your prompt here" [chat_id]')
        user_prompt = input("Prompt* : ")
        chat_id = input("Chat ID : ")

    if user_prompt:
        scraper = ChatGPTScraper()

        # Fixed translation instruction prepended to the prompt
        final_prompt = (
            "Please translate this Amharic text into English without altering "
            "its meaning (Markdown format). In your response, I only require "
            "the translated text; nothing else."
            + user_prompt
        )

        response_text = (
            scraper.scrape(final_prompt, chat_id)
            if chat_id
            else scraper.scrape(final_prompt)
        )

        # Append output to file
        with open("outputChatgpt.txt", "a", encoding="utf-8") as output_file:
            output_file.write(response_text)

        print("✅ Text extraction completed successfully.")
    else:
        sys.exit(1)
