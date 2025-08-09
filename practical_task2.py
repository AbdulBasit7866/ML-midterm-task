import re

def extract_keywords(text):
    tokens = re.findall(r"\w+", text.lower())
    keywords = [t for t in tokens if len(t) > 2]  # drop very short tokens like 'a' or 'to'
    return keywords

def simple_rag_response(query, documents):
    if not query or not documents:
        return "No query or documents provided."

    keywords = extract_keywords(query)
    retrieved = []

    for doc in documents:
        doc_lower = doc.lower()
        if any(k in doc_lower for k in keywords):
            retrieved.append(doc)

    retrieved_text = " ".join(retrieved) if retrieved else "(no relevant documents found)"
    generated_answer = f"Based on your query: {query}. "                        f"Relevant info: {retrieved_text}"
    return generated_answer


if __name__ == '__main__':
    query = "Explain Python loops"
    docs = ["Python loops allow iteration.", "Functions are reusable blocks.", "Loops can be for or while." ]
    print(simple_rag_response(query, docs))
