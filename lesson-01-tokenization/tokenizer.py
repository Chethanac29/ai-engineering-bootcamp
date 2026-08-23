# Writing my own tokenizer for the lesson-01-tokenization
text = "I love AI"

text_tokens = text.split(' ')

vocab = {
    "I" : 0,
    "love" : 1,
    "AI" : 2
}

token_ids = [vocab[x] for x in text_tokens]
print('Tokens are ', token_ids)