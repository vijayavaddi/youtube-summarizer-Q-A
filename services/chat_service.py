from config.llm_config import get_llm
from utils.prompt_builder import build_prompt


def run_llm(prompt, transcript):
    final_prompt = prompt.format(transcript=transcript)
    llm = get_llm()
    prompt = build_prompt()
    return llm.invoke(final_prompt).content


def qa_run_llm(question, transcript):
    llm = get_llm()
    prompt = build_prompt()
    final_prompt = prompt.format(text=transcript, question=question)
    return llm.invoke(final_prompt).content
