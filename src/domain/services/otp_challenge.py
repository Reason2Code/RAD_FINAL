"""OTP challenge value object for UC #1 (author: 524H0003)."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class OTPChallenge:
    challenge_id: str
    contact: str
    code: str
    attempts: int = 0
