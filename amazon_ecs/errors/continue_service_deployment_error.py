from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContinueServiceDeploymentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContinueServiceDeploymentError:
    def map(self, status_code: int, content: bytes) -> ContinueServiceDeploymentErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


continue_service_deployment_error_mapper: Final[
    ErrorMapper[ContinueServiceDeploymentErrorBody]
] = _ContinueServiceDeploymentError()
