import re
import json

from config import PARENT_METADATA_PATH, CLEAN_DOCUMENTS_PATH


# ****************** Loading Parent Metadata ******************

def load_parent_metadata(parent_metadata_path):

    with open(parent_metadata_path, "r", encoding="utf-8") as f:
        parent_metadata = json.load(f)

    return parent_metadata


# ****************** Loading Cleaned Documents ******************

def load_cleaned_documents(cleaned_documents_path):

    with open(cleaned_documents_path, "r", encoding="utf-8") as f:
        cleaned_documents = json.load(f)

    return cleaned_documents


# ****************** Extract Introduction Function ******************

def extract_introduction(chapter_text):

    pattern = re.compile(
        r'\A(.*?)(?=\(\s*[1١]\s*\))',
        re.DOTALL
    )

    match = pattern.search(chapter_text)

    if match:
        return match.group(1).strip()

    return None


# ****************** Extracting Parents Introductions ******************

def extract_parents_introductions(parent_metadata, cleaned_documents):

    parent_introductions = {}

    for parent_name, metadata in parent_metadata.items():

        # Collect pages belonging to the current parent
        parent_pages = [
            document["text"]
            for document in cleaned_documents
            if metadata["start_page"] <= document["page"] <= metadata["end_page"]
        ]

        # Merge pages in order
        parent_text = "\n".join(parent_pages)

        # Extract introduction
        intro = extract_introduction(parent_text)

        parent_introductions[parent_name] = intro

        
    #print(parent_introductions)
    return parent_introductions


# ****************** Testing Functions ******************

parent_metadata = load_parent_metadata(PARENT_METADATA_PATH)

cleaned_documents = load_cleaned_documents(CLEAN_DOCUMENTS_PATH)

parent_introductions = extract_parents_introductions(
    parent_metadata,
    cleaned_documents
)

print("Number of parent introductions:", len(parent_introductions))
