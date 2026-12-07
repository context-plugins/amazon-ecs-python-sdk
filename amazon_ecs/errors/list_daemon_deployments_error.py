from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDaemonDeploymentsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDaemonDeploymentsError:
    def map(self, status_code: int, content: bytes) -> ListDaemonDeploymentsErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_daemon_deployments_error_mapper: Final[ErrorMapper[ListDaemonDeploymentsErrorBody]] = _ListDaemonDeploymentsError()
