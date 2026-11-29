from langchain_core.runnables import RunnableLambda

from Vector_Database.db_retrieving import retriever

from LLM.llm_initialization import (
    generate_cloud,
    generate_local,
    LLM_MODEL,
)


# =========================================================
# 1. Build Context from Retrieved Results
# =========================================================

def build_context(results):

    if results.get("message") == "Parent not found":
        return ""

    context_parts = []
    route = results.get("route")

    # Parent -> Children
    if route == "parent_to_child":

        parent_documents = (
            results.get("parent", {}).get("documents") or []
        )
        context_parts.extend(parent_documents)

        child_documents = (
            results.get("children", {}).get("documents") or [[]]
        )

        if child_documents:
            context_parts.extend(child_documents[0])

    # Children -> Parent
    elif route == "child_to_parent":

        child_documents = (
            results.get("children", {}).get("documents") or [[]]
        )

        if child_documents:
            context_parts.extend(child_documents[0])

        parents = results.get("parents", {})

        for parent_result in parents.values():
            parent_documents = (
                parent_result.get("documents") or []
            )
            context_parts.extend(parent_documents)

    return "\n\n".join(
        text for text in context_parts if text
    )


# =========================================================
# 2. Retrieve from ChromaDB
# =========================================================

def retrieve_context(data):

    if isinstance(data, str):
        query = data
        mode = "cloud"

    elif isinstance(data, dict):
        query = data["query"]
        mode = data.get("mode", "cloud")

    else:
        raise TypeError(
            "Input must be a string or a dictionary."
        )

    print("\nRetrieving context from ChromaDB...")

    # ده هو الـRetrieve الفعلي
    results = retriever(
        query,
        top_k=5
    )

    context = build_context(results)

    print("Context retrieved successfully.")
    print(f"Context length: {len(context)} characters")

    if not context.strip():
        print("Warning: No context was retrieved.")

    return {
        "query": query,
        "context": context,
        "mode": mode,
    }


# =========================================================
# 3. Generate Answer
# =========================================================

def generate_response(data):

    query = data["query"]
    context = data["context"]
    mode = data["mode"]

    if not context.strip():
        return {
            "answer": "لم يتم العثور على معلومات مناسبة في الكتاب.",
            "llm_used": "Not used",
            "context": context,
        }

    # Cloud: Gemini -> Groq -> Qwen
    if mode == "cloud":

        answer, llm_used = generate_cloud(
            query=query,
            context=context,
        )

    # Local model
    elif mode == "local":

        answer = generate_local(
            query=query,
            context=context,
        )

        llm_used = f"Local: {LLM_MODEL}"

    else:
        raise ValueError(
            "mode must be 'cloud' or 'local'."
        )

    return {
        "answer": answer,
        "llm_used": llm_used,
        "context": context,
    }


# =========================================================
# 4. RAG Chain
# =========================================================

chain = (
    RunnableLambda(retrieve_context)
    | RunnableLambda(generate_response)
)


# =========================================================
# 5. Test
# =========================================================

if __name__ == "__main__":

    result = chain.invoke("ما فوائد العسل؟")

    print("\n" + "=" * 40)
    print("LLM USED:", result["llm_used"])
    print("=" * 40)

    print("\nANSWER:")
    print(result["answer"])

    print("\nRETRIEVED CONTEXT:")
    print(result["context"])