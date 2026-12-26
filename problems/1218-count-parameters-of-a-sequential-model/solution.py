import torch
import torch.nn as nn

def count_params():
	"""Build Sequential(Linear(4,8), ReLU, Linear(8,2)) and return trainable param count.

	Returns:
		int: total number of trainable parameters
	"""
	# TODO: build the model and sum p.numel() for trainable params
	model = nn.Sequential(
		nn.Linear(4, 8),  # weight.shape = (4, 8) and bias.shape = (8, ) || total shape = 4*8 + 8 = 32 + 8 = 40
		nn.ReLU(),
		nn.Linear(8, 2)   # weight.shape = (8, 2) and bias.shape = (2, ) || total shape = 8*2 + 2 = 16 + 2 = 18 
	)

	total = 0 

	for p in model.parameters():
		if p.requires_grad :
			total += p.numel()
	return total

print(count_params())