from pathlib import Path
import json
import fire

VLLM_DATA = Path("data/raw/vllm-0.10.1")

class FilesManager:
    def __init__(self, data_path: Path=VLLM_DATA):
        self.data_path = data_path
    
    def get_path_files(self) -> dict[str: list[Path], str: list[Path]]:
        valid = [".py", ".txt", ".md", ".json",]
        valid_paths = {"py_files": [], "valid_files": []}

        path = self.data_path
        for f in path.rglob("*"):
            if f.is_file() and f.suffix in valid:
                if f.suffix == ".py":
                    valid_paths["py_files"].append(str(f))
                else:
                    valid_paths["valid_files"].append(str(f))
        return valid_paths

    def find_unique_suffix(self) -> list[str]:
        path = self.data_path
        all_suffixes = set()
        for f in path.rglob("*"):
            if f.is_file():
                all_suffixes.add(f.suffix)
        return list(all_suffixes)