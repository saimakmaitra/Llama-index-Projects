from dotenv import load_dotenv
from llama_index.core import set_global_handler, VectorStoreIndex, SimpleDirectoryReader, StorageContext
import os
from llama_index.core import load_index_from_storage

load_dotenv()

PHOENIX_API_KEY = os.getenv("PHOENIX_API_KEY")
os.environ["OTEL_EXPORTER_OTLP_HEADERS"] = f"api_key={PHOENIX_API_KEY}"
set_global_handler(
    "arize_phoenix", endpoint="https://llamatrace.com/v1/traces"
)

documents = SimpleDirectoryReader("pdf/").load_data()

if os.path.exists("storage"):
    print("Loading index from storage...")
    storage_context = StorageContext.from_defaults(persist_dir="storage")
    index = load_index_from_storage(storage_context)
else:
    print("Creating new index...")
    index = VectorStoreIndex.from_documents(documents)
    index.storage_context.persist(persist_dir="storage")

query_engine = index.as_query_engine()

repsonse = query_engine.query("What is Autogen Studio? Please give as many details as possible.")
print(repsonse)