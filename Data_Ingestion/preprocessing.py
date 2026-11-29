# ============================== Imports ==============================

import json
import re
import unicodedata
from pathlib import Path

from config import OCR_EXTRACTED_DATA_PATH


# ============================== Reading OCR Data ==============================

def getting_text(extracted_raw_text_path):

    with open(extracted_raw_text_path, "r", encoding="utf-8") as f:

        data = [
            json.loads(line)
            for line in f
            if line.strip()
        ]

    print("Number of OCR records:", len(data))

    return data


# ============================== Cleaning Arabic Text ==============================

def clean_arabic_text(text):

    text = unicodedata.normalize("NFKC", text)

    # Remove Arabic Tatweel
    text = text.replace("ـ", "")

    # Normalize newlines
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Remove excessive spaces
    text = re.sub(r"[ \t]+", " ", text)

    # Remove spaces before punctuation
    text = re.sub(r"\s+([،؛:,.!?؟])", r"\1", text)

    # Normalize excessive newlines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


# ============================== Removing Arabic Diacritics ==============================

def remove_arabic_diacritics(text):

    arabic_diacritics = re.compile(
        r"[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED]"
    )

    return re.sub(arabic_diacritics, "", text)


# ============================== Correcting Specific Verses ==============================

def correct_verses(text):

    # Add confirmed OCR verse corrections here.

    return text


# ============================== Converting Arabic Digits ==============================

def arabic_to_english_digits(text):

    arabic_digits = "٠١٢٣٤٥٦٧٨٩"
    english_digits = "0123456789"

    translation = str.maketrans(
        arabic_digits,
        english_digits
    )

    return text.translate(translation)


# ============================== Correcting Specific Words ==============================

def correct_word(text):

    text = text.replace(
        "العيون: الأذن",
        "الأذن"
    )

    return text


# ============================== Extracting Book Pages ==============================

def extract_pages(data, start_page=19, end_page=238):

    extracted_pages = []

    current_page = start_page
    current_text = []

    # Match page number at the END of each OCR record
    pattern = r"([٠-٩0-9]{1,3})\s*$"

    for item in data:

        text = item["text"].strip()
        source = item.get("source", "")

        match = re.search(pattern, text)

        if match:

            page_number = int(
                arabic_to_english_digits(match.group(1))
            )

            # Remove page number from text
            text = text[:match.start()].strip()

            if text:
                current_text.append(text)

            # Save only when the detected number is the expected page
            if page_number == current_page:

                extracted_pages.append({
                    "source": source,
                    "page": current_page,
                    "text": "\n".join(current_text).strip()
                })

                current_text = []
                current_page += 1

                if current_page > end_page:
                    break

        else:

            # Record without a page marker
            if text:
                current_text.append(text)

    # Save remaining text if it belongs to the requested range
    if current_text and current_page <= end_page:

        extracted_pages.append({
            "source": data[-1].get("source", ""),
            "page": current_page,
            "text": "\n".join(current_text).strip()
        })

    return extracted_pages


# ============================== Applying All Functions ==============================

def apply(raw_data_path):

    data = getting_text(raw_data_path)

    for item in data:

        # Correct specific words
        if item.get("page") == 46:
            item["text"] = correct_word(item["text"])

        # Clean Arabic text
        item["text"] = clean_arabic_text(item["text"])

        # Remove diacritics
        item["text"] = remove_arabic_diacritics(
            item["text"]
        )

        # Convert Arabic digits to English digits
        item["text"] = arabic_to_english_digits(
            item["text"]
        )

        # Correct confirmed verses
        item["text"] = correct_verses(
            item["text"]
        )

    # Extract and organize book pages
    pages = extract_pages(data)

    print("Number of extracted pages:", len(pages))

    return pages


# ============================== Running Pipeline ==============================

clean_documents = apply(OCR_EXTRACTED_DATA_PATH)
