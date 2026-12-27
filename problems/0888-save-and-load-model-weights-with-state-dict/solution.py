import io
import torch


def copy_weights(src, dst):
    # Create an in-memory buffer
    buffer = io.BytesIO()

    # Save src's state_dict into the buffer
    torch.save(src.state_dict(), buffer)

    # Move cursor back to the beginning
    buffer.seek(0)

    # Load the state_dict from the buffer
    state_dict = torch.load(buffer)

    # Copy the weights into dst
    dst.load_state_dict(state_dict)