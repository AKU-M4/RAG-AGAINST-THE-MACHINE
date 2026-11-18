from pathlib import Path
import json
import fire

VLLM_DATA = Path("data/raw/vllm-0.10.1")

class FilesManager:
    def __init__(self, data_path: Path=VLLM_DATA):
        self.data_path = data_path
    
    def get_path_files(self) -> dict[str: list[Path]]:
        valid = [".py", ".txt", ".md", ".json", ".pdf", ".yaml", ".sh", ".yml"]

        path = self.data_path
        for f in path.rglob("*"):
            if f.is_file() and f.suffix in valid:
                if f.suffix == ".py":
                    all_valid_paths["python_files"].append(str(f))
                else:
                    all_valid_paths["valid_paths"].append(str(f))
        return all_valid_paths
    