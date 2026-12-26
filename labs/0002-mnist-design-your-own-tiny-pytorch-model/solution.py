import torch, torch.nn as nn

def build_model() -> nn.Module:
	"""
	Return a tiny nn.Module for MNIST classification (10 classes).
	IMPORTANT: If total trainable params > 2048, final accuracy will be set to 0.
	Tip: Consider very small convs, global average pooling, and tiny linear head.
	"""
	class TinyNet(nn.Module):
		def __init__(self):
			super().__init__()
			self.conv1 = nn.Conv2d(
			in_channels=1,
			out_channels=8,
			kernel_size=3,
			padding=1,
			bias=True
		)

			self.pool = nn.MaxPool2d(2)

			self.conv2 = nn.Conv2d(
				in_channels=8,
				out_channels=12,
				kernel_size=3,
				padding=1,
				bias=True
			)

			self.gap = nn.AdaptiveAvgPool2d(1)

			self.fc = nn.Linear(12, 10)

			self.act = nn.ReLU()

		def forward(self, x):
			x = self.act(self.conv1(x))
			x = self.pool(x)

			x = self.act(self.conv2(x))

			x = self.gap(x)
			x = x.flatten(1)

			return self.fc(x)
	return TinyNet()
