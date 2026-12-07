from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDaemonsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDaemonsError:
    def map(self, status_code: int, content: bytes) -> ListDaemonsErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_daemons_error_mapper: Final[ErrorMapper[ListDaemonsErrorBody]] = _ListDaemonsError()
