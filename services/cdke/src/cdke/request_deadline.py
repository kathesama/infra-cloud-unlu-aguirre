"""Propagate the consumer deadline into synchronous dependency adapters."""

from contextvars import ContextVar
from time import monotonic

deadline = ContextVar("cdke_request_deadline", default=None)


def time_left(ceiling: float) -> float:
    expires = deadline.get()
    if expires is None:
        return ceiling
    remaining = expires - monotonic()
    if remaining <= 0:
        raise TimeoutError("CDKE request deadline expired")
    return min(ceiling, remaining)
