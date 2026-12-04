"""Independent publisher-side agent manifest validation.

This is a *structural* gate only; not code auditing or an executable sandbox.
"""
from dataclasses import dataclass
from typing import Any, Mapping
import re

_ID = re.compile(r"^[a-zA-Z][a-zA-Z0-9._-]{0,63}$")
_SHA = re.compile(r"^[a-f0-9]{64}$")


@dataclass(frozen=True)
class CandidateManifest:
    game_id: str
    game_version: str
    agent_id: str
    agent_sha256: str
    policy: str
    seed: int


@dataclass(frozen=True)
class VerificationResult:
    accepted: bool
    reasons: tuple[str, ...]


def validate_candidate(
    candidate: CandidateManifest,
    *,
    allowed_game_id: str,
    allowed_version: str,
    allowed_policies: frozenset[str],
) -> VerificationResult:
    """Check a manifest without reading, importing or executing agent code."""
    reasons: list[str] = []
    for label, value in (("game_id", candidate.game_id), ("agent_id", candidate.agent_id),
                         ("policy", candidate.policy)):
        if not isinstance(value, str) or not _ID.fullmatch(value):
            reasons.append(f"invalid_{label}")
    if not isinstance(candidate.game_version, str) or not _ID.fullmatch(candidate.game_version):
        reasons.append("invalid_game_version")
    if not isinstance(candidate.agent_sha256, str) or not _SHA.fullmatch(candidate.agent_sha256):
        reasons.append("invalid_digest")
    if type(candidate.seed) is not int or not 0 <= candidate.seed <= 2**32 - 1:
        reasons.append("invalid_seed")
    if candidate.game_id != allowed_game_id:
        reasons.append("wrong_game")
    if candidate.game_version != allowed_version:
        reasons.append("wrong_version")
    if candidate.policy not in allowed_policies:
        reasons.append("unapproved_policy")
    return VerificationResult(not reasons, tuple(reasons))
