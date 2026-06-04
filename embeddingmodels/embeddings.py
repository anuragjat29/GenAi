from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file  


from langchain_google_genai import GoogleGenerativeAIEmbeddings
embedding = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
text = "What is the capital of France?"
texts = ["What is the capital of France?","what is the ", "who are you"]
embedding_result1 = embedding.embed_query(text, output_dimensionality=64)
embedding_result2 = embedding.embed_documents(texts, output_dimensionality=64)
print(embedding_result1)
print(embedding_result2)

# from dotenv import load_dotenv
# load_dotenv()  # Load environment variables from .env file  

# from langchain_openai import OpenAIEmbeddings
# embedding_model = OpenAIEmbeddings(model="text-embedding-3-large")
# text = "What is the capital of France?"
# embedding = embedding_model.embed_query(text)
# print(embedding)
