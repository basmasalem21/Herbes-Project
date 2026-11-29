import json

from config import PARENT_METADATA_PATH ,CHROMA_DB_PATH,PARENTS_COLLECTION_NAME,CHILDREN_COLLECTION_NAME

from Embedding.loading_embedding_model import model
import chromadb


from Vector_Database.db_creation import load_DataBase

client, parent_collection, child_collection = load_DataBase(
        CHROMA_DB_PATH

)

# =========================================================
# 1. Load Parents Metadata
# =========================================================

def load_parents_metadata(parents_metadata_path):

    with open(parents_metadata_path, "r", encoding="utf-8") as f:
        parent_metadata = json.load(f)

    return parent_metadata


# =========================================================
# 2. Handling Herbs Options (Canonical Names + Aliases)
# =========================================================

def get_handling_herbs_options(parent_metadata):

    herb_lookup = {}

    for parent_name, metadata in parent_metadata.items():

        if parent_name == "دليل العلاج بالأعشاب":
            continue

        # Canonical name
        herb_lookup[parent_name] = parent_name

        # Aliases
        for alias in metadata["aliases"]:
            herb_lookup[alias] = parent_name

    return herb_lookup


# =========================================================
# 3. Load Metadata and Create Herb Lookup
# =========================================================

parents_metadata = load_parents_metadata(PARENT_METADATA_PATH)

herb_lookup = get_handling_herbs_options(parents_metadata)


def retrieval_router(query, herb_lookup):

    query = query.strip()

    for name, canonical_name in herb_lookup.items():

        if name in query:
            return {
                "route": "parent_to_child",
                "herb": canonical_name
            }

    return {
        "route": "child_to_parent",
        "herb": None
    }





# =========================================================
# 4. Hierarchical Retrieval
# =========================================================

def retriever(query, top_k=5):

    # 1. Determine Retrieval Route
    route = retrieval_router(query, herb_lookup)

    # 2. Generate Query Embedding
    query_embedding = model.encode(
        [query],
        normalize_embeddings=True
    )

    # =====================================================
    # Parent-to-Child Retrieval
    # =====================================================

    if route["route"] == "parent_to_child":

        # 1. Retrieve Parent
        parent_result = parent_collection.get(
            where={
                "parent_name": route["herb"]
            },
            include=["documents", "metadatas"]
        )

        if not parent_result["ids"]:

            return {
                "route": route["route"],
                "message": "Parent not found"
            }

        parent_id = parent_result["ids"][0]

        # 2. Retrieve Children belonging to this Parent
        child_result = child_collection.query(
            query_embeddings=query_embedding.tolist(),
            n_results=top_k,
            where={
                "parent_id": parent_id
            }
        )

        return {
            "route": route["route"],
            "parent": parent_result,
            "children": child_result
        }

    # =====================================================
    # Child-to-Parent Retrieval
    # =====================================================

    else:

        # 1. Retrieve Children from all herbs
        child_result = child_collection.query(
            query_embeddings=query_embedding.tolist(),
            n_results=top_k
        )

        # 2. Retrieve their Parents
        retrieved_parents = {}

        for metadata in child_result["metadatas"][0]:

            parent_id = metadata["parent_id"]

            if parent_id not in retrieved_parents:

                parent_result = parent_collection.get(
                    ids=[parent_id],
                    include=["documents", "metadatas"]
                )

                retrieved_parents[parent_id] = parent_result

        return {
            "route": route["route"],
            "children": child_result,
            "parents": retrieved_parents
        }

