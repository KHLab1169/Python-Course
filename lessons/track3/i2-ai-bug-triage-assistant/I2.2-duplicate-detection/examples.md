# Examples for I2.2

## Worked example: Cosine similarity with TF-IDF vectors

Reports 0 and 1 share words like password and 500, so they score well above the unrelated pairs. TF-IDF only matches shared words; 'log in' and 'login' are different tokens to it, which is where sentence embeddings do better.

## Example 1: Ranking earlier reports by cosine similarity

All three originals ranked first, but look at why. The sign-in report matched #131 only through the word "password", and the sync report only through "sleep": "synchronisation halts after resume" and "sync stops when wakes" share nothing else. Remove those lucky words and both would be missed, the classic TF-IDF weakness that embeddings address. Low absolute scores like these are a warning sign worth reporting.

## Example 2: Why meaning-based vectors help, shown with a tiny synonym map

On exact words the two reports share only "sleep"; once synonyms map to the same concept, they share "sync", "stops", "wake" and "sleep" and the similarity jumps. A real embedding model learns these relationships from huge amounts of text instead of a hand-made map, which is why it improves recall on reworded duplicates.
