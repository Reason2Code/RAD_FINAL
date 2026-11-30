"""Reporting enumerations for UC #16 (author: 524H0006)."""
from __future__ import annotations

from enum import Enum


class ReportGenerationState(str, Enum):
    FILTERING = "FILTERING"
    QUERYING_AGGREGATES = "QUERYING_AGGREGATES"
    REPORT_RENDERED = "REPORT_RENDERED"
    ARCHIVED_LEDGER = "ARCHIVED_LEDGER"


class ReconciliationStatus(str, Enum):
    RECONCILED = "RECONCILED"
    VARIANCE_DETECTED = "VARIANCE_DETECTED"
    NO_COD_TRANSACTIONS = "NO_COD_TRANSACTIONS"
