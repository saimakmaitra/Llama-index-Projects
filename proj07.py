import nest_asyncio
import os
from dotenv import load_dotenv

nest_asyncio.apply()
load_dotenv()  # Loads .env file if present

from llama_parse import LlamaParse
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader

parser = LlamaParse(
    api_key="llx-HHBYAFz5orPvoCo7dV0Y4hX6MX4qjcF41tzNSSOoJb3dDZnr",
    result_type="markdown",
    verbose=True,
)

file_extractor = {".pdf": parser}
documents = SimpleDirectoryReader(
    "./pdf", file_extractor=file_extractor
).load_data()

index = VectorStoreIndex.from_documents(documents)

query_engine = index.as_query_engine()

response = query_engine.query("Who helped create this project?")
print(response)