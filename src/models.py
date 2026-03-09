"""Typed records for extracted dashboard content."""

from __future__ import annotations

from pydantic import BaseModel, Field


class DashboardRecord(BaseModel):
    record_id: str = Field(min_length=1)
    account_name: str
    amount: str
    status: str
    source_page: str
