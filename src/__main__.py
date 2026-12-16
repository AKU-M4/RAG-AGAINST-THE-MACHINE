from src.data_reading import FilesManager
from src.llm_model import LLM
import fire

exit_calls = ["exit", "done",]

def main() -> None:
    print("===== THIS IS RAG =====")
    print("instrunctions [ASK QUESTIONS] IF YOU WANT TO EXIT PROMPT 'EXIT'")
    file_reader = FilesManager()
    llm = LLM()
    
    all_files = file_reader.get_path_files()
    py_files, md_files = all_files["py_files"], all_files["valid_files"]

    user_question = input("[start] or [exit]")
    while user_question.lower() not in exit_calls:
        user_question = input("Prompt-->:  ")
        response = llm.generate(user_question)
        print(response)




if __name__ == "__main__":
    main()