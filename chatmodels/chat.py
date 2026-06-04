# chatgpt
# from dotenv import load_dotenv

# load_dotenv()  # Load environment variables from .env file


# from langchain.chat_models import init_chat_model



# model = init_chat_model("gpt-5.4")
# response = model.invoke("what is gemini?")
# print(response)

#Gemini 2.5 flash lite
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file
from langchain_google_genai import ChatGoogleGenerativeAI



model = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite")
# response = model.invoke("what is machine learning?")

response = model.invoke("Tell me 10 joke about bona(small).", temperature=0.9)
print(response.content)

#grok 
# from dotenv import load_dotenv

# from langchain_groq import ChatGroq

# load_dotenv()

# llm = ChatGroq(model="llama-3.1-8b-instant")

# response = llm.invoke("who will win IPL 2026 trophy in current season just answer based on current form and your analysis?")
# print(response.content)

# mistral 
# from dotenv import load_dotenv
# from langchain_mistralai import ChatMistralAI

# load_dotenv()

# llm = ChatMistralAI(model="mistral-small-latest", temperature=0.9)

# response = llm.invoke("Tell me a joke about bona(small).")

# print(response.content)



