from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RegisterContainerInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RegisterContainerInstanceError:
    def map(self, status_code: int, content: bytes) -> RegisterContainerInstanceErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


register_container_instance_error_mapper: Final[
    ErrorMapper[RegisterContainerInstanceErrorBody]
] = _RegisterContainerInstanceError()
