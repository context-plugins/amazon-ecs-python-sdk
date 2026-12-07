from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisassociateGatewayFromClusterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisassociateGatewayFromClusterError:
    def map(self, status_code: int, content: bytes) -> DisassociateGatewayFromClusterErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disassociate_gateway_from_cluster_error_mapper: Final[
    ErrorMapper[DisassociateGatewayFromClusterErrorBody]
] = _DisassociateGatewayFromClusterError()
