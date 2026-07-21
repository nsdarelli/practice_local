#chunking process
def chunk_text(text: str, chunk_size: int, chunk_overlap_size: int):
    chunk_start = 0
    chunks = []
    print(len(text))
    
    while chunk_start < len(text):
        chunk_end = chunk_start + chunk_size
        chunk = text[chunk_start:chunk_end]
        chunks.append(chunk)
        print(len(chunk))

        chunk_start = chunk_end - chunk_overlap_size

    return chunks, len(chunks)

print(chunk_text("This is a sample text that will be chunked into smaller pieces.", 10, 4))

#count vowels and consonants
def count_vc(s):
    vowels = set('aeiou')
    print(vowels)
    v_count = 0
    c_count = 0
    for ch in s.lower():
        if ch.isalpha():
            if ch in vowels: 
                v_count += 1
            else:
                c_count +=1

    return v_count, c_count

print(count_vc("Artificial Intelligence!!"))