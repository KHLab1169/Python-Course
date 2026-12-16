# End-to-end demo

Build a tiny RAG bot (TF-IDF retrieval over a few documents) and evaluate it with your harness, including one deliberate regression the gate catches.

## Hints

- Split the documents into one chunk per line, index them with TfidfVectorizer, and return the top k chunks above a minimum similarity. When nothing passes the threshold, the bot sees no context.
- Put the chunks in the user message as [file] text lines and parse [source: file] citations out of the reply. That way the source metric measures whether the model actually cites.
- For the offline demo, give FakeLLM a responder that answers with the best-matching context line and cites it only if the system prompt asks for citations. Then a prompt change that drops the citation instruction is a realistic regression your gate should catch.

## Explanation

This builds on every earlier exercise. The scripted model is deterministic, so the demo shows the harness doing its job: prompt v2 reads more naturally but loses citations, the source score drops and the gate fails. To evaluate a real model, swap FakeLLM for get_client() with EVALBENCH_PROVIDER=anthropic. Notice that v1 is not perfect either: the per-case table shows exactly which questions the retrieval threshold gets wrong, which is the starting point for real improvements.

## Checklist

- Build a tiny RAG bot (TF-IDF retrieval over a few documents) and evaluate it with your harness, including one deliberate regression the gate catches
- Questions without a good match get no context, and the bot refuses
- The deliberate regression makes the gate fail, and the fix makes it pass
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
