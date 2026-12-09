# Vector Databases

## What is a vector database?
A vector database stores embeddings, which are lists of numbers that represent the meaning of text, images or other data. It can quickly find the stored vectors closest to a query vector. This is called similarity search or semantic search.

## Embeddings
An embedding model maps text to a vector, for example 768 numbers. Texts with similar meaning end up close together, so "car" and "automobile" are near each other even though the words differ.

## Measuring similarity
- **Cosine similarity:** compares the angle between vectors. It is the most common choice for text.
- **Euclidean distance:** the straight-line distance between vectors.
- **Dot product:** fast, and equivalent to cosine similarity when vectors are normalised.

## Search methods
- **Exact search** compares the query to every vector. It is accurate but slow on large collections.
- **Approximate nearest neighbour (ANN)** methods such as HNSW trade a little accuracy for large speed gains.

## Popular options
- **Chroma:** simple, stores data in a local folder, good for small projects.
- **FAISS:** a fast similarity search library from Meta, with no built-in metadata filtering.
- **Qdrant, Weaviate, Pinecone:** full database servers or cloud services for larger systems.

## Metadata
Each vector can carry metadata such as the source file or category. Metadata filters let you search only part of the collection, for example one folder.
