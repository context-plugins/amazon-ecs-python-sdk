from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteCapacityProviderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteCapacityProviderError:
    def map(self, status_code: int, content: bytes) -> DeleteCapacityProviderErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_capacity_provider_error_mapper: Final[
    ErrorMapper[DeleteCapacityProviderErrorBody]
] = _DeleteCapacityProviderError()
