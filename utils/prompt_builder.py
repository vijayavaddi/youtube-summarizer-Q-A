from langchain_core.prompts import PromptTemplate


def build_prompt():
    template = """
You are an assistant answering questions based on the text.

text:
{text}

User Question:
{question}

Answer clearly using ONLY the above Youtube content.
"""

    return PromptTemplate(
        input_variables=["pdf_text", "question"],
        template=template)


def load_prompt(filename):
    with open(f"prompts/{filename}", "r") as f:
        return f.read()
