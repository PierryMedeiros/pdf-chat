import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_postgres import PGVector
 
load_dotenv()

google_api_key = os.getenv("GOOGLE_API_KEY")
if not google_api_key:
    raise ValueError("GOOGLE_API_KEY not found in environment variables.")

# DB
db_connection_string = os.getenv("DB_CONNECTION_STRING")
if not db_connection_string:
    raise ValueError("DB_CONNECTION_STRING not found in environment variables.")

embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001", google_api_key=google_api_key)

# inicia PGVector
vector_store = PGVector(
    embeddings=embeddings,
    collection_name="pdf_documents",
    connection=db_connection_string,
)

def search_documents(query: str):

    return vector_store.similarity_search_with_score(query, k=10)
