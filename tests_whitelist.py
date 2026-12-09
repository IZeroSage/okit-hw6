"""Attributes written by tests and read by unittest.mock or the HTTP client."""

from unittest.mock import Mock

from requests import Response

Mock.side_effect
Response.text
