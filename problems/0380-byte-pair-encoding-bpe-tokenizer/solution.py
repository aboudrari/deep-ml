def byte_pair_encoding(corpus: dict, num_merges: int) -> list:
    """
    Train a BPE tokenizer on the given corpus.
    """

    # Store the merges
    merges = []

    # Repeat the process for the requested number of merges
    for _ in range(num_merges):

        # Count all adjacent pairs
        pair_counts = {}

        for word, frequency in corpus.items():
            tokens = word.split()

            for i in range(len(tokens) - 1):
                pair = (tokens[i], tokens[i + 1])
                pair_counts[pair] = pair_counts.get(pair, 0) + frequency

        # Stop if there are no more pairs to merge
        if not pair_counts:
            break

        # Find the most frequent pair
        best_pair = max(pair_counts, key=pair_counts.get)

        # Save the merge
        merges.append(best_pair)

        # Merge the best pair in every word
        new_corpus = {}

        for word, frequency in corpus.items():
            tokens = word.split()

            new_tokens = []
            i = 0

            while i < len(tokens):
                if (
                    i < len(tokens) - 1
                    and (tokens[i], tokens[i + 1]) == best_pair
                ):
                    new_tokens.append(tokens[i] + tokens[i + 1])
                    i += 2
                else:
                    new_tokens.append(tokens[i])
                    i += 1

            # Convert tokens back to a string
            new_word = " ".join(new_tokens)

            # Keep the original frequency
            new_corpus[new_word] = frequency

        # Update the corpus for the next merge
        corpus = new_corpus

    return merges