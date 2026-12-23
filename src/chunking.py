from tqdm import tqdm
from pathlib import Path
from typing import Any, List, Dict
from src.data_models import MinimalSearchResults

class Chunk():
    def __init__(self, 
        file_paths: Dict[str, List[str]], 
        default_chunk_size=2000) -> None:

        self.file_paths = file_paths
        self.default_chunk_size = default_chunk_size

    def chunking_all(self, chunk_size: int | None = None) -> List:
        """ A chunking method that chunks through all the valid documents"""
        size = chunk_size if chunk_size else self.default_chunk_size
        py_files = self.file_paths["py_files"]
        md_files = self.file_paths["valid_files"]
        all_chunks: List = []
        
        #chunking through all the python files 
        for f in tqdm(py_files):
            text = Path(f).read_text(encoding="utf-8")
            all_chunks.extend(self.py_chunk(f, text, size))

        #chunking through all the markdown files
        for f in tqdm(md_files):
            text= Path(f).read_text(encoding="utf-8")
            all_chunks.extend(self.md_chunk(f, text, size))

        return all_chunks
    def slice_range(self, )

    def py_chunk(self, file_path:str, text:str, chunk_size: int) -> List[Dict]

        

    def md_chunk(self, file_path:str, text:str, chunk_size:int) -> List[Dict]
        
        lines = text.splitlines(keepends=True)
        for line in lines:
            if line.startswith("#", "##", "###")