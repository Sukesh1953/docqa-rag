def chunk_text(text: str, chunk_size: int, overlap: int) -> list[str]:
    """Split text into chunks of at most chunk_size characters.

    Consecutive chunks share `overlap` characters.
    """
    # Safety checks: refuse numbers that would break the loop
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if overlap < 0:
        raise ValueError("overlap must not be negative")
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    chunks = []                     # empty list that will hold the chunks
    start = 0                       # where the current chunk begins
    step = chunk_size - overlap     # how far the window slides each time

    while start < len(text):
        chunk = text[start:start + chunk_size]   # cut out one chunk
        chunks.append(chunk)                      # add it to the list
        start += step                             # slide the window forward

    return chunks