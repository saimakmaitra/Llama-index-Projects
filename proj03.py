from dotenv import load_dotenv
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
from llama_index.llms.openai import OpenAI

load_dotenv()

llm = OpenAI(model="gpt-4o-mini")
data = SimpleDirectoryReader("data/").load_data()
index = VectorStoreIndex.from_documents(data)

chat_engine = index.as_query_engine(chat_mode="best", llm=llm, verbose=True)

while True:
    text_input = input("User: ")
    if text_input == "exit":
        break
    reponse = chat_engine.query(text_input)
    print("Agent:", reponse)