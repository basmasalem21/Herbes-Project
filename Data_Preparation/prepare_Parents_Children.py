import re
import json

from config import PARENT_METADATA_PATH, CLEAN_DOCUMENTS_PATH
from Data_Preparation.parents_introduction import parent_introductions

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


# ****************** Extracting Parents Children ******************

child_pattern = re.compile(
    r'\(\s*([0-9٠-٩]+)\s*\)(.*?)(?=\(\s*[0-9٠-٩]+\s*\)|\Z)',
    re.DOTALL
)


def Extract_Parents_Children(parent_metadata, cleaned_documents, parent_introductions):

    parent_children = {}

    for parent_name, metadata in parent_metadata.items():

        # 1. Collect Parent Pages
        parent_pages = [
            document["text"]
            for document in cleaned_documents
            if metadata["start_page"] <= document["page"] <= metadata["end_page"]
        ]

        parent_text = "\n".join(parent_pages)

        # 2. Extract Children
        matches = list(child_pattern.finditer(parent_text))

        children = []

        for index, match in enumerate(matches):

            child_text = match.group(2).strip()

            children.append({
                "child_id": index + 1,
                "text": child_text
            })

        # 3. Collect Parent Data
        doc = {
            "start_page": metadata["start_page"],
            "aliases": metadata["aliases"],
            "end_page": metadata["end_page"],
            "introduction": parent_introductions.get(parent_name),
            "total_children": len(children),
            "children": children
        }

        parent_children[parent_name] = doc

    return parent_children


# ****************** Loading Data ******************

parent_metadata = load_parent_metadata(PARENT_METADATA_PATH)

cleaned_documents = load_cleaned_documents(CLEAN_DOCUMENTS_PATH)


# ****************** Building Hierarchy ******************

parents_children = Extract_Parents_Children(
    parent_metadata,
    cleaned_documents,
    parent_introductions
)
