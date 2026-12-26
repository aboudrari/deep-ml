import torch
import torch.nn as nn
import torch.optim as optim


class TinyCNN(nn.Module):
    """Small CNN: Conv2d -> ReLU -> pool -> (optional extras) -> Linear."""

    def __init__(self, img_size=8, n_classes=2):
        super().__init__()

        self.conv = nn.Conv2d(
            in_channels=1,
            out_channels=8,
            kernel_size=3,
            padding=1
        )

        self.relu = nn.ReLU()

        self.pool = nn.MaxPool2d(kernel_size=2)

        self.classifier = nn.Linear(
            8 * (img_size // 2) * (img_size // 2),
            n_classes
        )

    def forward(self, x):
        x = self.conv(x)
        x = self.relu(x)
        x = self.pool(x)

        x = torch.flatten(x, start_dim=1)

        logits = self.classifier(x)

        return logits


def build_model(img_size=8, n_classes=2):
    """Return an instance of your TinyCNN (or equivalent nn.Module)."""
    return TinyCNN(
        img_size=img_size,
        n_classes=n_classes
    )


def train_model(model, train_x, train_y, epochs=15, lr=0.01,
                batch_size=32, seed=0):
    """Train model on train_x/train_y and return the trained model."""

    # Make shuffling deterministic
    torch.manual_seed(seed)

    criterion = nn.CrossEntropyLoss()

    optimizer = optim.Adam(
        model.parameters(),
        lr=lr
    )

    model.train()

    n = train_x.shape[0]

    for epoch in range(epochs):

        # Shuffle training examples
        indices = torch.randperm(n)

        for start in range(0, n, batch_size):

            batch_indices = indices[start:start + batch_size]

            x_batch = train_x[batch_indices]
            y_batch = train_y[batch_indices]

            # 1. Clear old gradients
            optimizer.zero_grad()

            # 2. Forward pass
            logits = model(x_batch)

            # 3. Compute loss
            loss = criterion(logits, y_batch)

            # 4. Backpropagation
            loss.backward()

            # 5. Update weights
            optimizer.step()

    return model