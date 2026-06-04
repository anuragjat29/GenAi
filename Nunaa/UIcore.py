from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate

llm = ChatMistralAI(model="mistral-small-latest")

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an expert content analyst.

Analyze the following content and extract the most important information.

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
    )
])

st.title("Content Analyzer")

text = st.text_area("Enter Content", height=300)

if st.button("Analyze"):
    if text.strip():
        final_prompt = prompt.invoke({"content": text})
        result = llm.invoke(final_prompt)
        st.write(result.content)