import torch

def linear_backward(grad_output, x, W):
    # TODO: return (grad_input, grad_W, grad_b) for y = x @ W.T + b
    # grad_output = dL/dy
    # grad_input = dL/dX || shape = (N, in_features)
    # grad_W = dL/dW || shape = (out_features, in_features)
    # grad_b = dL/db || shape = (out_features,)
    # x.shape = (N, in)
    # W.shape = (out, in)
    # grad_output.shape = (N, out)
    y = x @ W.T  # y.shape = (N,in) @ (in,out) = (N,out)
    grad_input = grad_output @ W
    grad_W = grad_output.T @ x
    grad_b = grad_output.sum(dim=0)
    return (grad_input, grad_W, grad_b)
    



