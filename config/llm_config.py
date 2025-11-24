
from langchain_openai import AzureChatOpenAI

from config import keys


def get_llm():
    return AzureChatOpenAI(
        azure_endpoint=keys.get_key("AZURE_ENDPOINT"),
        api_key=keys.get_key("AZURE_API_KEY"),
        azure_deployment=keys.get_key("AZURE_DEPLOYMENT_NAME"),
        api_version=keys.get_key("AZURE_API_VERSION"),
        temperature=0.3,)
