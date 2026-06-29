import re


# ==========================================
# Clean Text
# ==========================================

def clean_text(text: str) -> str:
    """
    Clean extracted text by removing
    unnecessary spaces and new lines.
    """

    if not text:
        return ""

    text = re.sub(r"\s+", " ", text)

    return text.strip()


# ==========================================
# Format Retrieved Documents
# ==========================================

def format_docs(docs):
    """
    Convert retrieved LangChain Documents
    into a single context string.
    """

    if not docs:
        return ""

    context = ""

    for doc in docs:

        context += doc.page_content

        context += "\n\n"

    return context.strip()


# ==========================================
# Extract Unique Sources
# ==========================================

def extract_sources(docs):
    """
    Remove duplicate document/page combinations.
    """

    sources = []

    seen = set()

    for doc in docs:

        source = doc.metadata.get("source", "Unknown")

        page = doc.metadata.get("page", "N/A")

        key = (source, page)

        if key not in seen:

            seen.add(key)

            sources.append(
                {
                    "document": source,
                    "page": page
                }
            )

    return sources


# ==========================================
# Remove Duplicate Documents
# ==========================================

def remove_duplicate_documents(documents):
    """
    Remove duplicate chunks before storing.
    """

    unique_docs = []

    seen = set()

    for doc in documents:

        text = doc.page_content.strip()

        if text not in seen:

            seen.add(text)

            unique_docs.append(doc)

    return unique_docs


# ==========================================
# Build Context
# ==========================================

def build_context(docs):
    """
    Alias of format_docs().
    Useful if we later want to
    customize context formatting.
    """

    return format_docs(docs)