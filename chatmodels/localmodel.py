from langchain_huggingface import HuggingFacePipeline, ChatHuggingFace
from tiktoken import model 

llm = HuggingFacePipeline.from_model_id(
    model_id="Qwen/Qwen3-0.6B",
    task="text-generation"
    )

model = ChatHuggingFace(llm=llm)
response = model.invoke("What is the capital of France?")
print(response) 