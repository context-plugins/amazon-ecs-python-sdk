from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopServiceDeploymentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopServiceDeploymentError:
    def map(self, status_code: int, content: bytes) -> StopServiceDeploymentErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_service_deployment_error_mapper: Final[ErrorMapper[StopServiceDeploymentErrorBody]] = _StopServiceDeploymentError()
