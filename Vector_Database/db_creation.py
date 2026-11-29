import chromadb

from config import (
    CHROMA_DB_PATH,
    PARENTS_COLLECTION_NAME,
    CHILDREN_COLLECTION_NAME
)


# =========================================================
# Create Database
# =========================================================

def create_DataBase(database_path):

    from Data_Preparation.build_heirarchy_database import (
        parent_ids,
        parent_documents,
        parent_metadatas,
        child_ids,
        child_documents,
        child_metadatas
    )

    from Embedding.embedding_data import (
        parent_embeddings,
        child_embeddings
    )

    client = chromadb.PersistentClient(path=database_path)

    # Parents Collection
    parent_collection = client.get_or_create_collection(
        name=PARENTS_COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )

    # Children Collection
    child_collection = client.get_or_create_collection(
        name=CHILDREN_COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )

    # Save Parents
    parent_collection.upsert(
        ids=parent_ids,
        documents=parent_documents,
        embeddings=parent_embeddings.tolist(),
        metadatas=[
            {
                **metadata,
                "aliases": " | ".join(metadata["aliases"])
            }
            for metadata in parent_metadatas
        ]
    )

    # Save Children
    child_collection.upsert(
        ids=child_ids,
        documents=child_documents,
        embeddings=child_embeddings.tolist(),
        metadatas=[
            {
                **metadata,
                "aliases": " | ".join(metadata["aliases"])
            }
            for metadata in child_metadatas
        ]
    )

    print("Database created successfully!")

    return client, parent_collection, child_collection


# =========================================================
# Load Existing Database
# =========================================================

def load_DataBase(database_path):

    client = chromadb.PersistentClient(path=database_path)

    parent_collection = client.get_collection(
        name=PARENTS_COLLECTION_NAME
    )

    child_collection = client.get_collection(
        name=CHILDREN_COLLECTION_NAME
    )

    print("Existing ChromaDB loaded successfully!")

    print("Parents count:", parent_collection.count())
    print("Children count:", child_collection.count())

    return client, parent_collection, child_collection


# =========================================================
# Create Database Only When Running This File
# =========================================================

if __name__ == "__main__":

    client, parent_collection, child_collection = create_DataBase(
        CHROMA_DB_PATH
    )