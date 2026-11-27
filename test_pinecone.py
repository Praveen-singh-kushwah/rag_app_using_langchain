from haystack_integrations.components.generators.huggingface_api import (
    HuggingFaceAPIChatGenerator
)
import os
from dotenv import load_dotenv
from haystack.dataclasses import ChatMessage
from haystack.utils import Secret

# Load environment variables
load_dotenv()

HF_API_TOKEN = os.getenv("HF_API_TOKEN")

llm = HuggingFaceAPIChatGenerator(
    api_type="serverless_inference_api",
    api_params={
        "model": "Qwen/Qwen2.5-7B-Instruct",
        "provider": "featherless-ai"
    },
    token=Secret.from_env_var("HF_API_TOKEN")
)

messages = [
    ChatMessage.from_system(
        "You are a helpful AI assistant."
    ),
    ChatMessage.from_user(
        "Explain what Retrieval-Augmented Generation is."
    )
]

response = llm.run(messages)

print(response["replies"][0].text)