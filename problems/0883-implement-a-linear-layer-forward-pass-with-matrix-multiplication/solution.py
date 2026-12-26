import torch

def linear_forward(x: torch.Tensor, W: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
    # TODO: implement y = x W^T + b using PyTorch ops
    # x.shape = (N, in_features) 
    # W.shape = (out_features, in_features)
    # b.shape = (out_features,) 
    W = torch.transpose(W, 0, 1)
    return torch.matmul(x, W) + b 

