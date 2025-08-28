import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_postgres import PGVector

# Carrega as variaveis
load_dotenv()

google_api_key = os.getenv("GOOGLE_API_KEY")
if not google_api_key:
    raise ValueError("GOOGLE_API_KEY not found in environment variables.")

db_connection_string = os.getenv("DB_CONNECTION_STRING")
if not db_connection_string:
    raise ValueError("DB_CONNECTION_STRING not found in environment variables.")

loader = PyPDFLoader("document.pdf")
documents = loader.load()

# Divide o documento
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
docs = text_splitter.split_documents(documents)

# Initialize Google Generative AI embeddings
embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001", google_api_key=google_api_key)

# Inicializa PGVector
# Cria a tabela se n existir
vector_store = PGVector(
    embeddings=embeddings,
    collection_name="pdf_documents",
    connection=db_connection_string,
)

#sava no banco
vector_store.add_documents(docs)

print("PDF ingested successfully!")
