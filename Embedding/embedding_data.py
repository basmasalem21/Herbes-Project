from Data_Preparation.build_heirarchy_database import (
    parent_documents,
    child_embedding_texts
)

from Embedding.loading_embedding_model import model


def embed_documents(parent_documents, child_embedding_texts):

    # Parent embeddings
    parent_embeddings = model.encode(
        parent_documents,
        batch_size=8,
        show_progress_bar=True,
        normalize_embeddings=True
    )

    # Child embeddings
    child_embeddings = model.encode(
        child_embedding_texts,
        batch_size=8,
        show_progress_bar=True,
        normalize_embeddings=True
    )

    print("Parent embeddings:", parent_embeddings.shape)
    print("Child embeddings:", child_embeddings.shape)

    return parent_embeddings, child_embeddings


# Execution
parent_embeddings, child_embeddings = embed_documents(
    parent_documents,
    child_embedding_texts
)