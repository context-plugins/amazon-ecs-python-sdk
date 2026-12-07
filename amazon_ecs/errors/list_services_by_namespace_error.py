from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListServicesByNamespaceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListServicesByNamespaceError:
    def map(self, status_code: int, content: bytes) -> ListServicesByNamespaceErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_services_by_namespace_error_mapper: Final[
    ErrorMapper[ListServicesByNamespaceErrorBody]
] = _ListServicesByNamespaceError()
