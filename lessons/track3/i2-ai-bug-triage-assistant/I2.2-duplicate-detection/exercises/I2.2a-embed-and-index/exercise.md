# Embed and index

Build TF-IDF vectors as a baseline, with an optional sentence-transformers backend behind the same interface.

## Hints

- Define an Embedder Protocol with fit(texts) and encode(texts) returning a NumPy array of unit-length rows. Then any backend works with the same index.
- TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, stop_words='english') makes a good baseline. Import sentence_transformers only inside the SBERT class so the package stays optional.
- Because rows are unit length, vectors @ query gives cosine similarity for every stored report at once. Filter by date and number before taking the top k.

## Explanation

The Protocol means the index never knows which backend it has, so switching from TF-IDF to sentence embeddings is one argument. Unit-length vectors turn similarity search into a single matrix product. A common mistake is importing sentence_transformers at the top of the module, which makes the whole package fail to import on machines without it; the import lives inside the class so TF-IDF keeps working everywhere.

## Checklist

- Build TF-IDF vectors as a baseline, with an optional sentence-transformers backend behind the same interface
- Both backends return unit-length rows from the same Embedder Protocol
- Without sentence-transformers installed, the TF-IDF backend still works
- The code is split into functions with clear names, and has no leftover debug prints
