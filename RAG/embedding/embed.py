from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()

# Initialize Gemini's embedding model (supports output_dimensionality=768, 1536, or 3072)
embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001",
    output_dimensionality=768
)

documents = [
    Document(page_content="Python is easy to learn.",
        metadata={"source": "python.txt", "course": "Python"}),
    Document(page_content="Java supports OOP.",
        metadata={"source": "java.txt", "course": "Java"}),
    Document(page_content="LangChain builds LLM apps.",
       metadata={"source": "langchain.txt", "course": "AI"})
]

# Split and embed documents

splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=20)
chunks = splitter.split_documents(documents)

texts = [chunk.page_content for chunk in chunks]
doc_vectors = embeddings.embed_documents(texts)

print(f"Total embedded chunks: {len(doc_vectors)}")
records = [
 {
  "text": doc.page_content,
  "metadata": doc.metadata.copy(),
  "embedding": vector
  } for doc, vector in zip(documents, doc_vectors)
]
for record in records:
 print(f"content : {record['text']},\n metadata: {record['metadata']},\n embedding length: {len(record['embedding'])},\n embedding: {record['embedding'][0:5]}")

