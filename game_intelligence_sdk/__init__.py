"""B2B integration contracts. No bundled core engine or Hermes platform."""
from .contracts import CandidateManifest, validate_candidate, VerificationResult
__all__ = ["CandidateManifest", "validate_candidate", "VerificationResult"]
