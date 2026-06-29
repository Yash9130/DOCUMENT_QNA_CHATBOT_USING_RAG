from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser

from config import LLM_MODEL
from prompts import QA_PROMPT

from vector_db import get_retriever
from utils import (
    format_docs,
    extract_sources
)

load_dotenv()

# ==========================================
# LLM
# ==========================================

llm = ChatGroq(
    model=LLM_MODEL,
    temperature=0
)

parser = StrOutputParser()

retriever = get_retriever()


# ==========================================
# Ask Question
# ==========================================

def ask_llm(question: str):
    """
    Enterprise RAG Pipeline

    Returns:
    {
        "answer": "...",
        "sources": [...]
    }
    """

    # ------------------------------------------
    # Retrieve Relevant Documents
    # ------------------------------------------

    docs = retriever.invoke(question)

    if not docs:

        return {

            "answer": "I couldn't find this information in the uploaded documents.",

            "sources": []

        }

    # ------------------------------------------
    # Build Context
    # ------------------------------------------

    context = format_docs(docs)

    # ------------------------------------------
    # Prompt
    # ------------------------------------------

    prompt = QA_PROMPT.invoke(

        {

            "context": context,

            "question": question

        }

    )

    # ------------------------------------------
    # Generate Answer
    # ------------------------------------------

    response = llm.invoke(prompt)

    answer = parser.invoke(response).strip()

    # ------------------------------------------
    # If LLM says answer not found
    # Do NOT return any source
    # ------------------------------------------

    answer_lower = answer.lower()

    not_found_patterns = [

        "couldn't find",

        "could not find",

        "not found",

        "not available",

        "no information",

        "information is unavailable",

        "not mentioned",

        "does not mention"

    ]

    if any(pattern in answer_lower for pattern in not_found_patterns):

        return {

            "answer": answer,

            "sources": []

        }

    # ------------------------------------------
    # Extract Sources
    # ------------------------------------------

    sources = extract_sources(docs)

    return {

        "answer": answer,

        "sources": sources

    }