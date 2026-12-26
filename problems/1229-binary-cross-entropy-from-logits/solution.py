def bce_with_logits(logits, targets):
    loss = (
        torch.clamp(logits, min=0)
        - logits * targets
        + torch.log(1 + torch.exp(-torch.abs(logits)))
    )

    loss = torch.mean(loss)
    return round(loss.item(), 4)