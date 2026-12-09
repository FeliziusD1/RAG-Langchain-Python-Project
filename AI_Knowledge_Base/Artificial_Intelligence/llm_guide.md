# LLM Guide

## What is an LLM?
A large language model (LLM) is a neural network trained on large amounts of text to predict the next token. From this it learns to answer questions, summarise, translate and write code.

## Key terms
- **Token:** a piece of text, roughly three quarters of a word in English.
- **Context window:** the maximum number of tokens the model can read at once, including the prompt and the answer.
- **Parameters:** the learned weights. A 4B model has about four billion of them. More parameters usually means better quality but more memory and slower speed.
- **Temperature:** controls randomness. Low values give focused, repeatable answers. High values give more creative ones.
- **Hallucination:** a fluent answer that is wrong or invented.

## Running models locally
Tools such as Ollama download and run open models on your own computer. Without a GPU the model runs on the CPU, which is slower but works for small models. A rough rule is that a 4B model needs about 3 GB of memory and an 8B model about 5 GB when quantised.

## Quantisation
Quantisation stores the weights with fewer bits, for example 4-bit instead of 16-bit. It shrinks the model and speeds it up with a small loss of quality.

## Prompting tips
- Be specific about the task and the output format.
- Give the model the context it needs.
- Tell it what to do when it does not know.
- Use a low temperature for factual questions.
