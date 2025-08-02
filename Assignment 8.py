from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAI
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
import pandas as pd
import os
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

# ✅ Set your OpenAI API Key (use dotenv in production)
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")  

# ✅ Function to load and chunk CSV data
def load_and_chunk_csv(csv_path):
    df = pd.read_csv(csv_path)
    all_text = "\n".join(df.astype(str).values.flatten())
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n", ".", ",", " "],
        length_function=len
    )
    return splitter.split_text(all_text)

# ✅ Initialize HuggingFace Embeddings
emb = HuggingFaceEmbeddings(model_name="all-MiniLM-L12-v1")

# ✅ Load CSV and prepare chunks
texts = load_and_chunk_csv("Training Dataset.csv")

# ✅ Initialize Chroma vector store
vector_store = Chroma.from_texts(
    texts,
    embedding=emb,
    persist_directory="chroma_db"
)

# ✅ Define the answering function
def answer_query(query):
    docs = vector_store.similarity_search(query, k=5)
    context = "\n\n".join(str(doc) for doc in docs)
    llm = OpenAI(model="gpt-4o-mini", temperature=0)
    prompt = f"Use the context below to answer the question:\n\n{context}\n\nQ: {query}"
    return llm.invoke(prompt)

# ✅ Chat loop
if __name__ == "__main__":
    print("🔍 Ask me anything (type 'exit' to quit):\n")
    while True:
        question = input("❓ You: ")
        if question.lower() in ["exit", "quit"]:
            print("👋 Goodbye!")
            break
        answer = answer_query(question)
        print("\n🤖 Answer:\n", answer, "\n")
