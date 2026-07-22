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

#count char frequency
def frequency(s):
    frq = {}

    for ch in s:
        if ch.isalpha():
            frq[ch] = frq.get(ch, 0) + 1
    #return frq
    #return top 2nd value
    sorted_values = sorted(frq.items(), key=lambda x:x[1], reverse=True)[1]

    return sorted_values

print(frequency("Machine Learning!"))

#find duplicates
def duplicates(lst):
    seen = set()
    dups = set()

    for num in lst:
        if num in seen:
            dups.add(num)
        else:
            seen.add(num)

    return list(dups)

print(duplicates([1,1,2,3,3,4,4,5]))

#first unique character
from collections import Counter
def first_unique(s):
    counter = Counter(s)

    for ch in s:
        if counter[ch] == 1:
            return ch
        
    return None

print(first_unique("aabbcde"))