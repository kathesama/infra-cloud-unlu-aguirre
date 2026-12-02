"""Share the request deadline and commit admission between the API and its worker."""

from contextvars import ContextVar
from dataclasses import dataclass
from threading import Event
from time import monotonic


class PersistenceOutcomeUnknown(RuntimeError):
    """The worker cannot establish the outcome of a possibly submitted commit."""


@dataclass(frozen=True)
class AcknowledgedCommit:
    prediction: dict | None


class PredictionDeadline:
    def __init__(self, timeout_s: float):
        self._expires = monotonic() + timeout_s
        self._commit_may_have_started = Event()
        self._acknowledged_commit: AcknowledgedCommit | None = None

    def time_left(self, ceiling: float) -> float:
        remaining = self._expires - monotonic()
        if remaining <= 0:
            raise TimeoutError("CDKE request deadline expired")
        return min(ceiling, remaining)

    def start_commit(self, reserve_s: float) -> None:
        self._require_reserve(reserve_s)
        # Publish the possible submission before rechecking the deadline.
        self._commit_may_have_started.set()
        try:
            self._require_reserve(reserve_s)
        except TimeoutError:
            self.reject_commit()
            raise

    def _require_reserve(self, reserve_s: float) -> None:
        if self._expires - monotonic() < reserve_s:
            raise TimeoutError("Insufficient time reserved for PostgreSQL commit")

    def acknowledge_commit(self, prediction: dict | None) -> None:
        if monotonic() < self._expires:
            self._acknowledged_commit = AcknowledgedCommit(prediction)

    def acknowledged_commit(self) -> AcknowledgedCommit | None:
        return self._acknowledged_commit

    def reject_commit(self) -> None:
        self._commit_may_have_started.clear()

    def commit_may_have_started(self) -> bool:
        return self._commit_may_have_started.is_set()


deadline: ContextVar[PredictionDeadline | None] = ContextVar("cdke_request_deadline", default=None)


def time_left(ceiling: float) -> float:
    current = deadline.get()
    return ceiling if current is None else current.time_left(ceiling)
