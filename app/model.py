from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
import threading

_model = None
_tokenizer = None
_model_lock = threading.Lock()


def get_model():
    global _model, _tokenizer

    if _model is None:
        with _model_lock:
            if _model is None:  # Double-check locking
                print("Loading model for the first time...")
                _tokenizer = AutoTokenizer.from_pretrained("distilgpt2")
                _model = AutoModelForCausalLM.from_pretrained("distilgpt2")

    return _model, _tokenizer


def generate_text(prompt: str, max_new_tokens: int = 50, temperature: float = 1.0):
    model, tokenizer = get_model()

    inputs = tokenizer(prompt, return_tensors="pt")

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            temperature=temperature,
            do_sample=True,
        )

    return tokenizer.decode(outputs[0], skip_special_tokens=True)