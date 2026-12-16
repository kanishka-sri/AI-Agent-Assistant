
import time
import numpy as np
from pypdf import PdfReader
from google.genai import types

EMBED_MODEL = "gemini-embedding-001"


def extract_pdf_text(pdf_file):
    reader = PdfReader(pdf_file)
    text = "\n".join(
        page.extract_text() or "" for page in reader.pages
    )

    if not text.strip():
        raise ValueError("No readable text found in this PDF.")

    return text


def chunk_text(text, size=500, overlap=100):
    if size <= 0 or overlap < 0 or overlap >= size:
        raise ValueError("Invalid chunk size or overlap.")

    text = " ".join(text.split())
    chunks = []
    start = 0

    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap

    return chunks


def create_embeddings(client, texts, task):
    vectors = []

    for i in range(0, len(texts), 10):
        batch = texts[i:i + 10]

        for attempt in range(4):
            try:
                response = client.models.embed_content(
                    model=EMBED_MODEL,
                    contents=batch,
                    config=types.EmbedContentConfig(
                        task_type=task
                    ),
                )

                vectors.extend(
                    embedding.values
                    for embedding in response.embeddings
                )
                break

            except Exception as e:
                if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):
                    if attempt == 3:
                        raise
                    time.sleep(10 * (attempt + 1))
                else:
                    raise

    return np.asarray(vectors, dtype=np.float32)


def create_document_index(client, text, chunk_size=500, overlap=100):
    chunks = chunk_text(text, chunk_size, overlap)

    vectors = create_embeddings(
        client, chunks, "RETRIEVAL_DOCUMENT"
    )

    return chunks, vectors


def retrieve_chunks(client, question, chunks, vectors, top_k=3):
    query_vector = create_embeddings(
        client, [question], "RETRIEVAL_QUERY"
    )[0]

    chunk_norms = np.linalg.norm(vectors, axis=1)
    query_norm = np.linalg.norm(query_vector)

    if query_norm == 0 or np.any(chunk_norms == 0):
        raise ValueError("Invalid embedding vectors.")

    scores = vectors @ query_vector / (chunk_norms * query_norm)
    order = np.argsort(scores)[::-1][:top_k]

    return [
        (float(scores[i]), chunks[i])
        for i in order
    ]


def answer_from_context(client, question, found):
    context = "\n\n".join(chunk for score, chunk in found)

    prompt = f"""
Answer using ONLY the context below.
If the answer is unavailable, say "I don't know."

Context:
{context}

Question: {question}

Answer:
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )

    return response.text or "No answer generated."
