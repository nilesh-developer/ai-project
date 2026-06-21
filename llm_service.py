from langchain_openai import ChatOpenAI
from config import Config

llm = ChatOpenAI(
    model=Config.OPENAI_MODEL,
    api_key=Config.OPENAI_API_KEY,
    temperature=0.7
)