# text = "Payment requests sometimes fail due to database connection timeout."

# words = text.split()

# print(words)
# print(len(words))


# words = [
#     "Python", "is", "powerful", "and",
#     "useful", "for", "building", "AI",
#     "applications", "today"
# ]

# chunk_size = 3
# chunks = []

# for i in range(0, len(words), chunk_size):
#     chunk = words[i:i + chunk_size]
#     chunks.append(chunk)

# print(chunks)



import re

def chunk_text(text, chunk_size, overlap_sentences, source):

    sentences = re.split(r'(?<=[.!?])\s+', text.strip())

    chunks = []
    current_sentences = []
    current_word_count = 0

    for sentence in sentences:

        sentence_word_count = len(sentence.split())

        if current_sentences and current_word_count + sentence_word_count > chunk_size:

            chunk_text_content = " ".join(current_sentences)

            chunk_metadata = {
                "text": chunk_text_content,
                "source": source,
                "chunk_id": len(chunks)
            }

            chunks.append(chunk_metadata)

            current_sentences = current_sentences[-overlap_sentences:] if overlap_sentences > 0 else []
            current_word_count = sum(len(s.split()) for s in current_sentences)

        current_sentences.append(sentence)
        current_word_count += sentence_word_count

    if current_sentences:
        chunk_metadata = {
            "text": " ".join(current_sentences),
            "source": source,
            "chunk_id": len(chunks)
        }

        chunks.append(chunk_metadata)

    return chunks



if __name__ == "__main__":
    text = "Python is powerful and useful for building AI applications today."

    print(chunk_text(text, 5, 2, "sample.txt"))
    print(chunk_text(text, 4, 1, "sample.txt"))
    print(chunk_text(text, 3, 0, "sample.txt"))