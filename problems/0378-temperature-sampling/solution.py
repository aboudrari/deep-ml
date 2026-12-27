import numpy as np

def temperature_sampling(logits: np.ndarray, temperature: float) -> list:
	"""
	Compute temperature-scaled softmax probabilities from logits.
	
	Args:
		logits: 1D numpy array of raw model output scores
		temperature: float controlling distribution sharpness
	
	Returns:
		List of probabilities after temperature scaling
	"""
	
	# Temperature <= 0 → greedy / one-hot distribution
	if temperature <= 0:
		probs = np.zeros_like(logits, dtype=float)
		probs[np.argmax(logits)] = 1.0
		return probs.tolist()

	# Scale logits by temperature
	scaled_logits = logits / temperature

	# Numerical stability: subtract the maximum
	scaled_logits = scaled_logits - np.max(scaled_logits)

	# Exponentiate
	exp_logits = np.exp(scaled_logits)

	# Normalize
	probs = exp_logits / np.sum(exp_logits)

	return probs.tolist()