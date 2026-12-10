# Portfolio polish

Show it working end to end on a real small RAG system.

## Idea

The portfolio piece is the harness running **end to end on a real, small RAG system** (retrieval-augmented generation): a bot that answers questions from a handful of documents, such as a store's return policy or your homelab notes. RAG has two stages, and the harness should measure both.

**Retrieval**: split documents into chunks, turn chunks and questions into vectors, and return the chunks most similar to the question. TF-IDF with cosine similarity (scikit-learn) is a fine, transparent start; embedding models improve on it. Measure it with **recall@k**: for each golden case, is an expected source among the top k chunks? If retrieval misses the right chunk, no prompt can fix the answer. **Generation**: put the retrieved chunks in the prompt with an instruction to answer only from them and cite them, then score answers with the deterministic checks and the judge from the earlier lessons.

Show it working: a report table (per tag, retrieval recall and answer pass rate, before and after a change), a README that explains the method and the dataset, a CI job running the fast subset with the fake model, and one documented experiment, such as "chunk size 200 vs 500 words: recall@3 went from 0.72 to 0.88". That experiment is the story you tell in interviews.

## How

- Chunk documents (paragraphs or ~200–500 words with overlap); keep source ids.
- Retrieval: TF-IDF or embeddings + cosine similarity; top-k chunks.
- Retrieval metric: recall@k against expected sources in the golden set.
- Generation: prompt with chunks and a "use only these sources, cite them" instruction.
- Report per tag; document one before/after experiment.

## Common mistakes

**Measuring only final answers.** You cannot tell retrieval failures from generation failures. Measure both.

**No documented experiment.** A harness without a result is a toy. Show one change and its measured effect.

**Real API calls in CI on every push.** Use the fake model and a cached subset.

## Key points

- Evaluate RAG in two stages: retrieval (recall@k) and generation (checks and judge).
- TF-IDF is a transparent baseline; its misses motivate better retrieval.
- Report per tag to see where failures come from.
- Document one before/after experiment; it is the portfolio story.
