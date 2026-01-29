# Amharic OCR & Translation Pipeline (GUI Automation)

## 📌 Overview

This project was created to **automatically translate the book of Clementos**.

The original material was a **scanned PDF** containing **Amharic and Ge'ez (Gueez)** text.
Because the document was image-based, no direct text extraction was possible.

To solve this, we built a **step-by-step automation pipeline** combining external tools and custom scripts.

High-level workflow:

1. **Scanned PDF → cropped images**
2. **Images → Amharic text (OCR)** using Google Translate
3. **Amharic text → English (or other languages)** using ChatGPT

---

## 🧠 Why This Approach?

### ❌ What does NOT work well

* ChatGPT: image → Amharic text (OCR) ❌
* Google Translate: image → English translation ❌ (quality is not satisfactory)

### ✅ What works better

* Google Translate: image → **Amharic text only** ✅
* ChatGPT: **Amharic text → English (or other language)** ✅

➡️ This project automates that exact workflow.

---

## 🧩 Project Structure

```
project/
├── ExtractTextImage.py        # Google Translate OCR automation (image → Amharic text)
├── ChatGPTScraper.py            # ChatGPT automation (Amharic text → translation)
├── bouton_parcourir.png         # UI reference image (Browse button)
├── bouton_copier.png            # UI reference image (Copy button)
├── bouton_close.png             # UI reference image (Close button)
├── copy.png                     # UI reference image (ChatGPT copy button)
├── images/                      # Folder containing Amharic images
├── outputChatgpt.txt            # Translation output
└── README.md
```

---

## 📄 Source Preparation (PDF → Images)

The book of Clementos was provided as a **scanned PDF** mixing **Amharic and Ge'ez**.

We used **[https://www.ilovepdf.com](https://www.ilovepdf.com)** for preprocessing:

* Crop pages to remove the Ge'ez text
* Convert each PDF page into a separate **JPG image**

These images are then used as input for the OCR step.

---

## ⚙️ Requirements

* Python 3.9+
* Firefox browser
* Python libraries:

```bash
pip install pyautogui pyperclip
```

⚠️ **Important**: PyAutoGUI requires a graphical desktop environment.

---

## 🖼️ Step 1 – Amharic OCR using Google Translate

### Manual preparation (MANDATORY)

Before running `ExtractTextImage.py`, you MUST:

1. Open **Google Translate** in your browser
2. Select:

   * **Source language**: Auto-detect *or* Amharic
   * **Target language**: **Amharic**
3. Use Google Translate **ONLY for transcription**, NOT translation

📌 Reason:

* Google Translate has good Amharic OCR
* Direct translation quality is poor

---

### Run the OCR script

```bash
python ExtractTextImage.py image.jpg output.txt images
```

What it does:

* Uploads the image to Google Translate
* Copies the **Amharic text output**
* Saves it into `output.txt`

---

## 🌍 Step 2 – Translation using ChatGPT

Once you have clean Amharic text, use the ChatGPT automation script.

```bash
python ChatGPTScraper.py amharic_text.txt <chat_id>
```

The script:

* Opens a ChatGPT conversation
* Sends the Amharic text
* Asks ChatGPT to translate it
* Copies and saves the translated output

---

## ⚠️ Important Limitations (READ CAREFULLY)

These scripts are **NOT production-grade**.

Known fragile points:

* Fully dependent on GUI automation
* Screen resolution, DPI scaling, OS theme can break detection
* UI changes on Google Translate or ChatGPT will break scripts
* Clipboard is overwritten during execution
* No timeout protection in image-detection loops

➡️ These scripts are intended for **quick automation, research, or one-off processing**.

---

## 💡 Recommendations

* Run scripts on a **dedicated machine or VM**
* Avoid touching mouse/keyboard while scripts run
* Keep browser zoom at 100%
* Use consistent screen resolution
* Capture UI button images (`*.png`) on your own system if needed

---

## 🔮 Possible Improvements

Future enhancements could include:

* Timeout and retry limits
* Clipboard backup/restore
* Configurable delays
* OCR via dedicated libraries (Tesseract with Amharic training)
* Official OpenAI API for translation step

---

## 📜 Disclaimer

This project uses **unofficial GUI automation**.

It may violate terms of service of automated websites.
Use at your own risk.

---

## ✅ Summary

✔ Google Translate = Amharic OCR
✔ ChatGPT = High-quality translation
✔ Separation of concerns = better results

If you need a **clean, API-based, production-ready pipeline**, this project is a prototype — not the final solution.



