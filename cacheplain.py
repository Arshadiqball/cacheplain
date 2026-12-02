"""cacheplain — say what the cache reused."""
from __future__ import annotations


def explain(reused_tokens: int, new_tokens: int) -> str:
    if isinstance(reused_tokens, bool) or isinstance(new_tokens, bool):
        raise TypeError("token counts must be ints")
    if not isinstance(reused_tokens, int) or not isinstance(new_tokens, int):
        raise TypeError("token counts must be ints")
    if reused_tokens < 0 or new_tokens < 0:
        raise ValueError("token counts must be >= 0")
    return f"Reused {reused_tokens} cached tokens and computed {new_tokens} new tokens."
