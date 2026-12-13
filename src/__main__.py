from src.data_reading import FilesManager
import fire

def main() -> None:
    print("===== THIS IS RAG =====")
    file_reader = FilesManager()
    all_files = file_reader.get_path_files()
    python_files = all_files["py_files"]
    other_files = all_files["valid_files"]

    suffixes = file_reader.find_unique_suffix()

    print(suffixes)
    # print(f"==== THESE ARE THE PYTHON FILES ====\n{python_files[0:10]}" + "\n" * 5)

    # print(f"==== THESE ARE THE OTHER FILES ====\n{other_files[0:10]}" + "\n" * 5)

if __name__ == "__main__":
    main()