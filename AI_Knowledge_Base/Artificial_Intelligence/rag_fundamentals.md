# RAG Fundamentals

## What is RAG?
Retrieval-Augmented Generation (RAG) combines a search step with a language model. Instead of relying only on what the model memorised during training, the system first retrieves relevant passages from your own documents and gives them to the model as context for its answer.

## Why use RAG?
- Answers are grounded in your documents, which reduces hallucination.
- Knowledge can be updated by changing the documents, with no retraining.
- Sources can be cited so answers can be checked.
- Private data can stay on your own machine when the model runs locally.

## The pipeline
1. **Ingest:** load documents and split them into chunks.
2. **Embed:** turn each chunk into a vector with an embedding model.
3. **Store:** save the vectors in a vector database.
4. **Retrieve:** embed the user question and find the most similar chunks (top-k).
5. **Generate:** put the chunks and the question into a prompt and let the LLM answer.

## Chunking
Chunks that are too large dilute the meaning and waste context. Chunks that are too small lose context. A common starting point is 500 to 1000 characters with about 10 to 15 percent overlap. Splitting by Markdown heading keeps related text together.

## Common problems
- Retrieval returns the wrong chunks: tune chunk size, top-k or the embedding model.
- The model ignores the context: tell it in the prompt to answer only from the context.
- No relevant chunk exists: the model should say it does not know.
