"""Collection utility functions."""

import functools
from typing import Callable, List, Optional, TypeVar

T = TypeVar("T")


def add_unique(items: List[T], item: T) -> bool:
    """Add item to list if not already present. Returns True if added."""
    if item not in items:
        items.append(item)
        return True
    return False


def remove_item(items: List[T], item: T) -> bool:
    """Remove item from list if present. Returns True if removed."""
    if item in items:
        items.remove(item)
        return True
    return False


def require_non_empty(func: Callable) -> Callable:
    """Decorator that returns None when the first argument is an empty sequence."""

    @functools.wraps(func)
    def wrapper(items: list, *args, **kwargs) -> Optional[float]:
        if not items:
            return None
        return func(items, *args, **kwargs)

    return wrapper
