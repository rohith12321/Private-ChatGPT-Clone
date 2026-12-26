from llama_index.llms.ollama import Ollama
from config.settings import Settings

settings = Settings()
OLLAMA_URL = settings.OLLAMA_URL

# Module level cache (So that same model need not be called for multiple prompts)
_current_model_name = None
_current_llm_instance = None

def get_ollama_llm(model_name: str):
    global _current_model_name, _current_llm_instance

    if _current_model_name == model_name or _current_llm_instance is not None:
        return _current_llm_instance
    
    llm = Ollama(
        model=model_name,
        base_url=OLLAMA_URL,
        request_timeout=300.0,
        context_window=4096,
        thinking=False,
    )
    _current_model_name = model_name
    _current_llm_instance = llm
    return llm

if __name__ == "__main__":
    check_llm = get_ollama_llm(model_name = "qwen3.5:4b")
    print(check_llm)
    print(type(check_llm))
    response = check_llm.complete("What is binary search?")
    print(response.text)
