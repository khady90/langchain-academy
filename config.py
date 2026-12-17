import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model


def get_model():
    load_dotenv()
    return init_chat_model(os.environ["MODEL_PROVIDER"])
