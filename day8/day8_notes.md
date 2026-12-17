# Day 8 Notes - How LLMs See Text (Tokenizers)

## What I did
* Tested how tiktoken cuts words, then turned a token count into a cost.

## What I saw
* 'unbelievable' = 3 tokens: un + bel + ievable. The cut does not follow meaning.
* 'un-be-liev-able' = 5 tokens: messy text costs more.
* 'strawberry' = 3 tokens (st + raw + berry), 'Strawberry' = 3 tokens (Str + aw + berry), but ' strawberry' with a space in front = 1 token.
* My paragraph was 229 characters and 54 tokens, about 4.2 characters per token. With a pretend price of $1 per million tokens, 10,000 requests would cost about $0.54.

## What I learned
* The space is part of the token. ' strawberry' with a space is one common chunk, so it is 1 token, but without the space it is split into 3 pieces.
* BPE decides tokens by merging the chunks that appear together most often in lots of text. Common words and word parts become single tokens, and rare words stay in pieces.
* A long chat costs more per turn because the whole history is sent again every turn, so there are more tokens, and the long answers the model generates become part of that history.
* The model sees tokens, not letters, which is why it can struggle with questions like how many r's are in strawberry.
