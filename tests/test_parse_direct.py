"""Regression coverage for JSON extraction from model replies."""

import pytest

from vtqa.methods import parse_direct


@pytest.mark.parametrize(
    "reply, expected",
    [
        ('{"answer": ["Paris"]} Note: {see table}', ["paris"]),
        ('Here is the result: {"answer":"Paris"}', ["paris"]),
        ('<think>{"answer":"Rome"}</think>{"answer":["Paris"]}', ["paris"]),
        ('{"metadata":{"answer":"Rome"}} {"answer":["Paris"]}', ["paris"]),
        ('{see below} {"answer":["Paris"]} {"answer":["Rome"]}', ["paris"]),
        ('{"answer":["Paris {France}"]}', ["paris {france}"]),
        ('{"answer":[]}', []),
        ('No JSON here.\nParis', ["paris"]),
        ('{"metadata":true}\nParis', ["paris"]),
        ('  ', []),
    ],
)
def test_parse_direct(reply, expected):
    assert parse_direct(reply) == expected
