import json
from config import PARENTS_CHILDREN_PATH


# ************************ LOADING Parents_Children ************************

def load_parents_children(parents_children_path):

    with open(parents_children_path, "r", encoding="utf-8") as f:
        parent_children = json.load(f)

    return parent_children


# ************************ BUILDING HIERARCHY DATA ************************

def Build_Heirarchy_Data(parent_children):

    parent_ids = []
    parent_documents = []
    parent_metadatas = []

    child_ids = []
    child_documents = []
    child_embedding_texts = []
    child_metadatas = []

    for parent_index, (parent_name, parent_data) in enumerate(parent_children.items()):

        parent_id = f"parent_{parent_index}"

        aliases_text = ", ".join(parent_data.get("aliases", []))

        # ---------------- Parent ----------------

        introduction = parent_data.get("introduction")

        if introduction and introduction.strip():

            parent_ids.append(parent_id)
            parent_documents.append(introduction)

            parent_metadatas.append({
                "parent_name": parent_name,
                "aliases": aliases_text,
                "start_page": parent_data["start_page"],
                "end_page": parent_data["end_page"]
            })

        # ---------------- Children ----------------

        for child in parent_data["children"]:

            child_text = child["text"].strip()

            if not child_text:
                continue

            child_id = f"{parent_id}_child_{child['child_id']}"

            child_ids.append(child_id)
            child_documents.append(child_text)

            child_embedding_texts.append(
                f"{parent_name}\n{child_text}"
            )

            child_metadatas.append({
                "parent_id": parent_id,
                "parent_name": parent_name,
                "aliases": aliases_text,
                "child_id": child["child_id"],
                "start_page": parent_data["start_page"],
                "end_page": parent_data["end_page"]
            })

    return (
        parent_ids,
        parent_documents,
        parent_metadatas,
        child_ids,
        child_documents,
        child_embedding_texts,
        child_metadatas
    )


# ************************ EXECUTION ************************

parent_children = load_parents_children(PARENTS_CHILDREN_PATH)

(
    parent_ids,
    parent_documents,
    parent_metadatas,
    child_ids,
    child_documents,
    child_embedding_texts,
    child_metadatas
) = Build_Heirarchy_Data(parent_children)