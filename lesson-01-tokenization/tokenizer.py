# Writing my own tokenizer for the lesson-01-tokenization
text = "I love Python"

text_tokens = text.split(' ')

vocab = {
    "I" : 0,
    "love" : 1,
    "AI" : 2,
    "<UNK>" : 3
}

token_ids = [vocab[x] if x in vocab else vocab["<UNK>"] for x in text_tokens]
print('Tokens are ', token_ids)