from transformers import AutoTokenizer, AutoModelForCasualLM

MODEL_NAME = "Qwen/Qwen3-0.6B "

class LLM:
    def __init__(self, model_name=MODEL_NAME) -> None:
        self.mdoel_name = model_name
        self.AutoTokenizer = 