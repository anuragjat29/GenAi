from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv
load_dotenv()
from langchain_core.prompts import ChatPromptTemplate
llm = ChatMistralAI(model="mistral-small-latest")

prompt = ChatPromptTemplate.from_messages([
    ("system",
"""You are an expert content analyst.

Analyze the following content and extract the most important information.

Content:
{content}

Instructions:
- Identify the title/name.
- Identify the content type.
- Extract genre/category.
- Extract key people involved.
- Extract release/publication information.
- Extract important dates.
- Extract locations mentioned.
- Extract major achievements, awards, or milestones.
- Extract important facts.
- Provide a concise summary.

Format the response as:

Title:
...

Content Type:
...

Genre:
...

Key People:
...

Release Information:
...

Important Dates:
...

Locations:
...

Achievements / Awards:
...

Important Facts:
- ...
- ...
- ...

Summary:
...
"""
),
(
    "human",
    """
    Analyze the following content:

    {content}
    """
)  ])

para = input("Enter the para : ")
final_prompt = prompt.invoke({"content" : para})

result = llm.invoke(final_prompt)
print(result.content)

