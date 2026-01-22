import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("Warning: GEMINI_API_KEY not found in .env file")

def get_answer(query: str, search_results: list) -> str:
    """
    Generates an answer to the query based on the search results using Gemini.
    """
    if not search_results:
        return "I couldn't find any relevant documents in the intranet to answer your question."

    # Prepare context
    context_text = ""
    for i, result in enumerate(search_results):
        context_text += f"--- DOCUMENT {i+1} ({result['url']}) ---\n"
        context_text += result['content'] + "\n\n"

    # specific instructions for the persona
    prompt = f"""
    You are a helpful assistant for the URV University Intranet.
    Answer the user's question based ONLY on the provided context documents.
    If the answer is not in the documents, say you don't know.
    Cite the document URL when using information from it.

    USER QUESTION: {query}

    CONTEXT DOCUMENTS:
    {context_text}
    
    ANSWER:
    """

    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model='gemini-2.0-flash',
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"Error generating answer: {e}"
