from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser

llm = ChatMistralAI(model="mistral-small-latest")



class Movie(BaseModel):
    title: str
    published_year: Optional[int] = None
    genre: List[str]
    director: Optional[str] = None
    cast: List[str]
    rating: Optional[float] = None
    summary: str
        
parser = PydanticOutputParser(pydantic_object=Movie)

prompt = ChatPromptTemplate.from_messages([
     (
        "system",
        """
You are an expert movie information extractor.

Extract the movie information from the given paragraph.

{format_instructions}

Return only the requested format.
"""
    ),
    (
        "human",
        """
Content:

{content}
"""
    )
])

st.title("Content Analyzer")

text = st.text_area("Enter Content", height=300)

if st.button("Analyze"):
    if text.strip():
        final_prompt = prompt.invoke({
            "content": text,
            "format_instructions": parser.get_format_instructions()
        })

        result = llm.invoke(final_prompt)

        try:
            parsed_result = parser.parse(result.content)
            st.json(parsed_result.model_dump())
        except Exception as e:
            st.error(f"Parsing Error: {e}")
            st.write(result.content)