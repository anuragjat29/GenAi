from langchain_huggingface import HuggingFaceEndpointEmbeddings
from dotenv import load_dotenv
load_dotenv()
llm = HuggingFaceEndpointEmbeddings(model="BAAI/bge-small-en-v1.5")

text = "MY name is anurag"
result = llm.embed_query(text)
print(result)