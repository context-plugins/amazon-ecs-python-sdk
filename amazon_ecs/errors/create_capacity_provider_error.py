from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateCapacityProviderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateCapacityProviderError:
    def map(self, status_code: int, content: bytes) -> CreateCapacityProviderErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_capacity_provider_error_mapper: Final[
    ErrorMapper[CreateCapacityProviderErrorBody]
] = _CreateCapacityProviderError()
