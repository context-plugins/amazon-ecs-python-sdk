from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutAttributesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutAttributesError:
    def map(self, status_code: int, content: bytes) -> PutAttributesErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_attributes_error_mapper: Final[ErrorMapper[PutAttributesErrorBody]] = _PutAttributesError()
