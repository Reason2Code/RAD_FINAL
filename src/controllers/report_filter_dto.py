"""Report filter data transfer object for UC #16 (author: 524H0006)."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass
class ReportFilterDTO:
    hub_id: str | None = None
    brand_id: str | None = None
    start_date: datetime | None = None
    end_date: datetime | None = None
    remitted_cash_amount: Decimal | int | str | None = None
