import numpy as np

def generate_greedy(model, idx: list, max_new_tokens: int, context_size: int) -> list:

    idx = np.array([idx])

    for _ in range(max_new_tokens):

        # Crop to the last context_size tokens
        idx_cond = idx[:, -context_size:]

        # Get logits from the model
        logits = model(idx_cond)

        # Take logits from the last time step
        logits = logits[:, -1, :]

        # Pick the token with the highest logit
        next_token = np.argmax(logits, axis=-1)

        # Append the new token
        idx = np.concatenate([idx, next_token[:, None]], axis=1)

    return idx[0].tolist()