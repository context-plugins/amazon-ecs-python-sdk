from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AssociateGatewayWithClusterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AssociateGatewayWithClusterError:
    def map(self, status_code: int, content: bytes) -> AssociateGatewayWithClusterErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


associate_gateway_with_cluster_error_mapper: Final[
    ErrorMapper[AssociateGatewayWithClusterErrorBody]
] = _AssociateGatewayWithClusterError()
