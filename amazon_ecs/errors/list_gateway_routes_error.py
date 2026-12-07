from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListGatewayRoutesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListGatewayRoutesError:
    def map(self, status_code: int, content: bytes) -> ListGatewayRoutesErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_gateway_routes_error_mapper: Final[ErrorMapper[ListGatewayRoutesErrorBody]] = _ListGatewayRoutesError()
