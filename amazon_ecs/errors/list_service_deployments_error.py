from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListServiceDeploymentsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListServiceDeploymentsError:
    def map(self, status_code: int, content: bytes) -> ListServiceDeploymentsErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_service_deployments_error_mapper: Final[
    ErrorMapper[ListServiceDeploymentsErrorBody]
] = _ListServiceDeploymentsError()
