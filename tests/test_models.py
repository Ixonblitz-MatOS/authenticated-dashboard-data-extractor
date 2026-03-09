from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1]))

from src.models import DashboardRecord


def test_dashboard_record_model() -> None:
    record = DashboardRecord(
        record_id='1',
        account_name='Acme',
        amount='10.00',
        status='paid',
        source_page='/dashboard/orders',
    )
    assert record.record_id == '1'
    assert record.status == 'paid'
