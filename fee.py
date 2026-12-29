RATES = {
    "standard": 100,
    "priority": 150,
    "express": 200,
}

def calculate_fee(kind: str, quantity: int) -> int:
    if quantity < 1:
        raise ValueError("Quantity must be at least 1.")
    if kind not in RATES:
        raise ValueError(f"Unknown delivery type: {kind}")
    return quantity * RATES[kind]