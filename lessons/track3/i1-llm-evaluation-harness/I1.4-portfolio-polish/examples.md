# Examples for I1.4

## Worked example: TF-IDF retrieval in a few lines

TF-IDF scores words that are rare across the documents higher, so 'express' and 'delivery' point straight at the right chunk. A score of 0 means no shared words at all, which is a useful signal that the bot should refuse.

## Example 1: TF-IDF retrieval measured with recall@k

Recall@k shows how often the right chunk is in the top k results. The miss is the interesting part: TF-IDF only matches shared words, and "headphones broke" shares none with "electronics" and "manufacturing defects", so nothing was retrieved at all, and a larger k cannot help. "Send something back" only succeeded because the question also said "refund". That weakness motivates trying embeddings, exactly the before/after experiment to document.

## Example 2: The whole pipeline with a fake model, scored per tag

Scoring retrieval and answers separately per tag shows where a system fails: here "Can mattresses be returned?" overlapped equally with the general returns chunk and retrieved the wrong one, so its answer failed too: a retrieval problem that no prompt change would fix. With the fake model the whole pipeline runs in CI for free; real runs swap in the provider.
