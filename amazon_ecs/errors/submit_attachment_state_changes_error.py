from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SubmitAttachmentStateChangesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SubmitAttachmentStateChangesError:
    def map(self, status_code: int, content: bytes) -> SubmitAttachmentStateChangesErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


submit_attachment_state_changes_error_mapper: Final[
    ErrorMapper[SubmitAttachmentStateChangesErrorBody]
] = _SubmitAttachmentStateChangesError()
