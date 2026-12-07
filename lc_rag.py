from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_chroma import Chroma

load_dotenv()

# 1. Load
pages = PyPDFLoader("sample.pdf").load()

# 2. Chunk
splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=150)
chunks = splitter.split_documents(pages)

# 3-4. Embed + store
embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
db = Chroma.from_documents(chunks, embeddings, persist_directory="lc_chroma_db")

# 5-6. Retrieve
retriever = db.as_retriever(search_kwargs={"k": 4})

# 7-8. Augment + generate
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

question = "REPLACE with a question from your PDF"
docs = retriever.invoke(question)
context = "\n\n".join(f"[page {d.metadata.get('page', 0) + 1}] {d.page_content}" for d in docs)

answer = llm.invoke(
    f"Answer using ONLY the context. If not found, say you don't know.\n\n"
    f"<context>\n{context}\n</context>\n\nQuestion: {question}"
)
print(answer.content)