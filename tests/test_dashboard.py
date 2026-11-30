import os
import unittest
from unittest.mock import patch

import pandas as pd
import app as dashboard
from ai.chat import AIUnavailableError, get_client


class DashboardTests(unittest.TestCase):
    def setUp(self):
        self.client = dashboard.app.test_client()
        self.cache = patch.multiple(dashboard, threat_cache=[], df_cache=pd.DataFrame())
        self.cache.start()
        self.addCleanup(self.cache.stop)

    def test_empty_dashboard_api(self):
        response = self.client.get("/api/threats")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"threats": [], "stats": {}, "metrics": {"total_analyzed": 0}})

    def test_empty_refresh_with_no_network(self):
        with patch.object(dashboard, "get_threats", return_value=[]):
            response = self.client.get("/api/refresh")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["total"], 0)

    def test_incomplete_offline_records(self):
        from core.eda import clean_threats, get_stats
        frame = clean_threats([{"ip": "192.0.2.1"},
                               {"ip": "192.0.2.2", "status": "online"}])
        self.assertEqual(len(frame), 2)
        self.assertEqual(frame["threat_type"].tolist(), ["unknown", "unknown"])
        self.assertEqual(frame["source"].tolist(), ["unknown", "unknown"])
        self.assertEqual(frame["date_added"].tolist(), ["", ""])
        self.assertEqual(frame["is_active"].tolist(), [0, 1])
        self.assertEqual(get_stats(frame)["total"], 2)
        self.assertEqual(clean_threats([{"status": "online"}]).iloc[0]["ip"], "unknown")
        self.assertTrue(clean_threats([]).empty)

    def test_invalid_chat_payloads(self):
        for payload in (None, [], {}, {"question": 1}, {"question": "  "}, {"question": "x" * 2001}):
            with self.subTest(payload=payload):
                response = self.client.post("/api/chat", json=payload)
                self.assertEqual(response.status_code, 400)

    def test_unconfigured_ai(self):
        with patch.dict(os.environ, {"GEMINI_API_KEY": ""}):
            with self.assertRaises(AIUnavailableError):
                get_client()
            self.assertEqual(self.client.post("/api/chat", json={"question": "test"}).status_code, 503)
            self.assertEqual(self.client.post("/api/report").status_code, 503)

    def test_upstream_failure_does_not_expose_details(self):
        with patch.object(dashboard, "ask_ai", side_effect=RuntimeError("sensitive upstream detail")):
            response = self.client.post("/api/chat", json={"question": "test"})
        self.assertEqual(response.status_code, 502)
        self.assertNotIn("sensitive upstream detail", response.get_data(as_text=True))


if __name__ == "__main__":
    unittest.main()
