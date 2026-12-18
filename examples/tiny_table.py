"""Run from the repository root with: python -m examples.tiny_table."""

from contextlib import closing

import pandas as pd

from vtqa.db import load_tables, safe_execute
from vtqa.scoring import rows_to_answer, same_answer


def main():
    items = pd.DataFrame(
        {"name": ["pear", "plum", "apple"], "price_cents": [180, 95, 140]}
    )
    question = "Which fruit has the lowest price?"
    query = "SELECT name FROM items ORDER BY price_cents LIMIT 1"
    expected = ["plum"]

    with closing(load_tables({"items": items})) as connection:
        result = safe_execute(connection, query)
    if not result.ok:
        raise SystemExit(result.error)

    answer = rows_to_answer(result.rows)
    if not same_answer(answer, expected):
        raise SystemExit(f"Expected {expected}, got {answer}")
    print(question)
    print(f"Answer: {answer[0]}")


if __name__ == "__main__":
    main()
