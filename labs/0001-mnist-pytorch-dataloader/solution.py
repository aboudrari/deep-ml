import torch

class MyTransform:
    def __call__(self, x: torch.Tensor) -> torch.Tensor:
        """
        x: (1, 28, 28) float tensor in [0,1]
        Return: transformed tensor, same shape/dtype.
        Must be non-identity and deterministic.
        """
        # TODO: implement your custom transformation logic here

        # Change contrast and brightness
        x = x * 1.2 + 0.05

        # Keep values bounded
        x = x.clamp(0.0, 1.0)

        return x
