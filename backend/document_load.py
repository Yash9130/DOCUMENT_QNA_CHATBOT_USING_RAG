from pathlib import Path
from typing import List

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    Docx2txtLoader
)

from utils import clean_text


SUPPORTED_EXTENSIONS = {
    ".pdf": PyPDFLoader,
    ".txt": TextLoader,
    ".docx": Docx2txtLoader,
}


def load_single_document(file_path: str):
    """
    Load a single document and enrich metadata.
    """

    path = Path(file_path)

    extension = path.suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"Unsupported file format: {extension}")

    # Create Loader

    if extension == ".txt":

        loader = TextLoader(
            file_path,
            encoding="utf-8"
        )

    else:

        loader = SUPPORTED_EXTENSIONS[extension](file_path)

    documents = loader.load()

    # Clean text + metadata

    for index, doc in enumerate(documents):

        doc.page_content = clean_text(doc.page_content)

        metadata = dict(doc.metadata)

        metadata["source"] = path.name

        metadata["file_type"] = extension.replace(".", "")

        # -------------------------------
        # Fix Page Number
        # -------------------------------

        page = metadata.get("page")

        if page is None:
            metadata["page"] = index + 1
        else:
            metadata["page"] = page + 1

        doc.metadata = metadata

    return documents


def load_documents(file_paths: List[str]):
    """
    Load multiple documents.
    """

    all_documents = []

    for file_path in file_paths:

        docs = load_single_document(file_path)

        all_documents.extend(docs)

    return all_documents