import os
from dotenv import load_dotenv
from typing import Literal, Optional, Any
from pydantic import BaseModel, Field
from utils.config_loader import load_config
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI

class ConfigLoader:
    def __init__(self):
        print(f"Loaded config......")
        self.config = load_config()


class ModelLoader(BaseModel):
    model_provider = Literal["groq","openai"] = "groq"