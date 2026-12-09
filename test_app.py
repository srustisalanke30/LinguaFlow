
import os
import unittest

os.environ["DATABASE_URL"] = "sqlite:///:memory:"

from app import app, db


class LinguaFlowTests(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_missing_audio(self):
        response = self.client.post("/api/transcribe")
        self.assertEqual(response.status_code, 400)

    def test_empty_transcript(self):
        response = self.client.post(
            "/api/history",
            json={"title": "Test", "text": ""}
        )
        self.assertEqual(response.status_code, 400)

    def test_history(self):
        response = self.client.get("/api/history")
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(response.get_json(), list)

    def test_transcript_crud(self):
        response = self.client.post(
            "/api/history",
            json={
                "title": "Test session",
                "text": "Hello world"
            }
        )

        self.assertEqual(response.status_code, 201)
        transcript_id = response.get_json()["id"]

        try:
            response = self.client.put(
                f"/api/history/{transcript_id}",
                json={
                    "title": "Updated session",
                    "text": "Updated transcript"
                }
            )
            self.assertEqual(response.status_code, 200)

            response = self.client.get("/api/history")
            records = response.get_json()

            self.assertTrue(any(
                record["id"] == transcript_id
                and record["text"] == "Updated transcript"
                for record in records
            ))
        finally:
            response = self.client.delete(
                f"/api/history/{transcript_id}"
            )

        self.assertIn(response.status_code, [200, 204])


if __name__ == "__main__":
    unittest.main()
