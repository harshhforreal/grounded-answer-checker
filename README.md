# Grounded Answer Checker

A small Python function and browser demo that compare answer sentences with a reference text.

The checker labels a sentence SUPPORTED when all its main words appear in the reference, PARTIAL when some do, and UNSUPPORTED when none do. This simple word-matching approach can miss paraphrases and does not understand negation.

Run the examples:

    python -m unittest -v

Open index.html to try the browser demo. It runs locally in your browser.
