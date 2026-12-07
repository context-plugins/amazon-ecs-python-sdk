from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListGatewayClusterAssociationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListGatewayClusterAssociationsError:
    def map(self, status_code: int, content: bytes) -> ListGatewayClusterAssociationsErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_gateway_cluster_associations_error_mapper: Final[
    ErrorMapper[ListGatewayClusterAssociationsErrorBody]
] = _ListGatewayClusterAssociationsError()
