from dotenv import load_dotenv
load_dotenv()
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

llm = ChatMistralAI(model="mistral-small-latest")

print("Choose your Mode ")
print("1. Anger")
print("2. Sad")
print("3. Funny")
choice = int(input("Enter the Choice :-"))
if choice == 1:
    mode = "Anger"
elif choice == 2:
    mode = "Sad" 
else :
    mode = "Funny"
messages=[SystemMessage(content=f"You are {mode} AI")]

print("------------- Welcome to my Application (enter 0 to exit) ------------")
while 1:
    prompts = input("You : ")
    if(prompts == "0"):
        break;
    messages.append(HumanMessage(content=prompts))
    result = llm.invoke(messages)
    messages.append(AIMessage(content=result.content))
    print("BOT : ",result.content)

print(messages)