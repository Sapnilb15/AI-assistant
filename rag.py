import os
import google.generativeai as genai
from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv
import sys 

sys.dont_write_bytecode = True      # IDEs will sometimes convert python into byte code which can 
                                    # cause old code to be used when you want your changes to show.
                                    # This setting should prevent that.

load_dotenv()

# change these in your .env file
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

COLLECTION_NAME = "pdf_documents" # should match the collection created in qdrant_setup.py
EMBEDDING_MODEL = "all-MiniLM-L6-v2" # you can use any SentenceTransformer model
GEMINI_MODEL = "gemini-1.5-flash" # change this whatever model you want to use

genai.configure(api_key=GEMINI_API_KEY)
qdrant_client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)
embedding_model = SentenceTransformer(EMBEDDING_MODEL)
llm = genai.GenerativeModel(GEMINI_MODEL)

def get_rag_response(user_query: str, score_threshold: float = 0.2) -> str:
    """
    Function to get RAG response for a user query.

    params:
        user_query: The query string from the user.
        score_threshold: Minimum similarity score for a document to be included.

    returns:
        The generated response from the LLM.
    """
    # retrieve relevant documents
    query_vector = embedding_model.encode(user_query).tolist()
    
    search_results = qdrant_client.search(
        collection_name=COLLECTION_NAME,
        query_vector=query_vector,
        limit=10  # retrieve top 10 most relevant documents
    )
    
    context = ""

    for result in search_results:
        score_percentage = round(result.score * 100, 2)  
        if result.score >= score_threshold:
            print(f"found with Score: {score_percentage}%")
            print(f"Text: {result.payload['text'][:200]}\n")  # show snippet
            context += result.payload['text'] + "\n\n"
        else:
            print("skipped result because its score is below threshold: " + str(score_threshold))

    if not context.strip():
        return "No documents matched the threshold."

    # prompt
    prompt = f"""
    You are a helpful AI assistant. Answer the user's question based on the following context.
    If the context doesn't contain the answer, state that you don't have enough information.

    Context:
    {context}

    Question:
    {user_query}

    Answer:
    """

    # generate the response
    try:
        response = llm.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"An error occurred: {str(e)}"
