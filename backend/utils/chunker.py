from transformers import AutoTokenizer

# Initialize tokenizer globally to avoid reloading
tokenizer = AutoTokenizer.from_pretrained("t5-base")

def chunk_text(text: str, max_tokens: int = 512, overlap: int = 50):
    """
    Splits text into chunks that fit within the model's context window.
    Uses token-based splitting with overlap to preserve context.
    """
    tokens = tokenizer.encode(text)
    
    # If text fits in one chunk
    if len(tokens) <= max_tokens:
        return [tokenizer.decode(tokens, skip_special_tokens=True)]
    
    chunks = []
    start = 0
    end = max_tokens
    
    while start < len(tokens):
        # Extract chunk tokens
        chunk_tokens = tokens[start:end]
        chunk_text = tokenizer.decode(chunk_tokens, skip_special_tokens=True)
        chunks.append(chunk_text)
        
        # Move sliding window
        start += (max_tokens - overlap)
        end = start + max_tokens
        
    return chunks