from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutClusterCapacityProvidersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutClusterCapacityProvidersError:
    def map(self, status_code: int, content: bytes) -> PutClusterCapacityProvidersErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_cluster_capacity_providers_error_mapper: Final[
    ErrorMapper[PutClusterCapacityProvidersErrorBody]
] = _PutClusterCapacityProvidersError()
