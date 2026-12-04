# LinkedIn post (draft, owner edits freely)

How does a brain remember what happened where, without words for it?

Since October I have been building a model of the hippocampus out of spiking neurons and learning rules measured in real cells. It lives simulated days in a small world, forms memories on its own (no labels, no scripted answers), and is asked to recall them when it returns to a place.

This is experimental work in progress, not a finished result. Where it stands today:
- Recall is precise: 88 to 93% of the recalled cells belong to the right memory.
- 95% of everyday events form their own memory trace.
- But recall is still weak: 44 to 61% for strong memories, against my target of 75%.
- And adding new content to an existing memory does not work yet.

Every test was written down before it ran, with predicted outcomes and their probabilities, and scored afterwards, misses included. About 135 tests so far.

The work is built with AI assistants (Claude) under my direction: they write the code, run the tests and review each other; I set the questions, targets, budget and scope. The AI does not produce the numbers. Every number comes from a saved simulation run, and you can recompute the main ones yourself.

The attached report explains the model, the method and the results. The proof pack (DOI link below) holds every declaration and report, the raw data behind the main table, and a short script that recomputes it, so you do not have to take my word for any number.

I am looking for help: recordings of hippocampal ensembles across several days, data on how often memories are replayed during rest, critical reviews from computational neuroscientists, and anyone willing to replicate one result.

Proof pack (data, records and a script to recompute the numbers): https://doi.org/10.5281/zenodo.24839824

#neuroscience #computationalneuroscience #hippocampus #memory #openscience
