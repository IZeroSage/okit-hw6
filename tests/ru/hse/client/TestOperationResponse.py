from unittest import TestCase
from unittest.mock import patch

import requests

from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.ApiClient import ApiClient


class TestOperationResponse(TestCase):
    def test_java_numeric_wire_format(self):
        # Base64(ObjectOutputStream.writeObject(value)), produced by JDK 21.
        samples = [
            (
                -37,
                "rO0ABXNyAA5qYXZhLmxhbmcuTG9uZzuL5JDMjyPfAgABSgAFdmFsdWV4cgAQ"
                "amF2YS5sYW5nLk51bWJlcoaslR0LlOCLAgAAeHD/////////2w==",
            ),
            (
                12.5,
                "rO0ABXNyABBqYXZhLmxhbmcuRG91YmxlgLPCSilr+wQCAAFEAAV2YWx1ZXhy"
                "ABBqYXZhLmxhbmcuTnVtYmVyhqyVHQuU4IsCAAB4cEApAAAAAAAA",
            ),
        ]
        for value, data in samples:
            with self.subTest(value=value):
                wire = "0|2|" + data
                self.assertEqual(OperationResponse.from_string(wire).body, value)
                self.assertEqual(OperationResponse(0, value).to_result_string(), wire)

    def test_nested_text_with_separator(self):
        wire = "4|3|5|1|left|right"
        response = OperationResponse.from_string(wire)
        self.assertEqual(response.to_result_string(), wire)
        self.assertEqual(
            str(response), "INCORRECT RESPONCE[UNDEFINED ERROR[left|right]]"
        )

    def test_malformed_data(self):
        for wire in ("not-a-code", "0|2|@@", "0|2|AQID", "0|4|text", "0|1"):
            with self.subTest(wire=wire):
                self.assertEqual(
                    OperationResponse.from_string(wire).code,
                    OperationResponse.UNDEFINED_ERROR,
                )


class TestApiTransport(TestCase):
    @patch("ru.hse.client.ApiClient.requests.post")
    def test_withdraw_returns_server_response(self, post):
        post.return_value.text = "0|1|confirmed"
        client = ApiClient("https://example.invalid/")
        response = client.withdraw("alice", 3, 5.0)
        self.assertEqual(response.body, "confirmed")
        post.assert_called_once_with(
            "https://example.invalid/account/withdraw",
            json={"login": "alice", "session": 3, "amount": 5.0},
            timeout=10,
        )

    @patch("ru.hse.client.ApiClient.requests.post")
    def test_timeout_and_http_error_remain_distinct(self, post):
        client = ApiClient("https://example.invalid")
        post.side_effect = requests.Timeout("mock timeout")
        self.assertEqual(
            client.get_balance("alice", 3).code, OperationResponse.CONNECTION_ERROR
        )
        post.side_effect = None
        post.return_value.raise_for_status.side_effect = requests.HTTPError(
            "mock error"
        )
        self.assertEqual(
            client.get_balance("alice", 3).code, OperationResponse.UNDEFINED_ERROR
        )
