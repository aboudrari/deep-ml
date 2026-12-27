import numpy as np

def get_batch(data: np.ndarray, block_size: int, batch_size: int, seed: int) -> np.ndarray:
	# Your code here
	#data = np.array(data)

	rng = np.random.default_rng(seed)
	# Random starting position
	offsets  = rng.integers(               # offsets = [12, 13]  =  data[12:16]
    0,
    len(data) - block_size,
    size=batch_size
	)

	x = []
	y = []

	for i in offsets:
		x.append(data[i : i + block_size]) 
		y.append(data[i + 1 : i + 1 + block_size])

	return  np.stack([x, y])

data = np.arange(20)
out = get_batch(data, block_size=4, batch_size=2, seed=0)
print(out.tolist())