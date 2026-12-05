import unittest
from unittest.mock import Mock

from pipeline import config
from pipeline.ingest import IngestionError, fetch_daily_weather


class TestIngestion(unittest.TestCase):
    def test_rejects_malformed_daily_payload(self):
        for payload in (None, [], {"daily": None}, {"daily": []}):
            with self.subTest(payload=payload):
                session = Mock()
                session.get.return_value.json.return_value = payload
                with self.assertRaises(IngestionError):
                    fetch_daily_weather(
                        config.LOCATIONS[0], "2026-01-01", "2026-01-02",
                        session=session, max_retries=1,
                    )
