from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings

load_dotenv()

llm_model=ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0)

embedding_model=GoogleGenerativeAIEmbeddings(model="models/embedding-001")