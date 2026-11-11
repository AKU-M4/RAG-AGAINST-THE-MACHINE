from pathlib import Path
import json
import fire

valid = [".py", ".txt", ".md", ".json"]

VLLM_DATA = Path("data/raw/vllm-0.10.1")

class Rag:
    def __init__(self, data_path: Path=VLLM_DATA):
        self.data_path = data_path
    
    def search(self) -> None:
        path = self.data_path
        for f in path.rglob("*py"):
            if f.is_file() and f.suffix in valid:
                print(f)
    