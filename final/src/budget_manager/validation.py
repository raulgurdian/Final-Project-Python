"""All the rules in one place. Every check raises ValueError with a clear message."""

import math
import re
from datetime import date

import pandas as pd

from budget_manager.models import CATEGORIES, CURRENCIES, FIELDS, KINDS, Transaction


def check_id(text: str) -> str:
    """'T' and at least three digits, like T001: the same shape that 'add' creates.

    Group decision (from Eric's version): a free-text id let typos such as X15 through.
    """
    if not text:
        raise ValueError("id must not be empty")
    if not re.fullmatch(r"T[0-9]{3,}", text):
        raise ValueError(f"id must be 'T' followed by at least 3 digits, like T001, got {text!r}")
    return text


def check_amount(text: str) -> float:
    """Turn the text into an amount, which must be a number greater than 0."""
    if "," in text:
        # From Eric's version: say why, because 18,50 could mean 18.50 or 1850.
        raise ValueError(f"amount must use '.' for decimals, got {text!r} (18,50 could mean 18.50 or 1850)")
    try:
        amount = float(text)
    except ValueError:
        raise ValueError(f"amount must be a number, got {text!r}") from None
    if not math.isfinite(amount):  # float() accepts "inf" and "nan"
        raise ValueError(f"amount must be a finite number, got {text!r}")
    if amount <= 0:
        raise ValueError(f"amount must be > 0, got {text}")
    if round(amount, 2) != amount:
        raise ValueError(f"amount can have at most 2 decimals, got {text}")
    if not re.fullmatch(r"[0-9]+(\.[0-9]+)?", text):  # float() accepts "1_000" and "1e3"
        raise ValueError(f"amount must be plain digits such as 1250.50, got {text!r}")
    return amount


def check_choice(name: str, value: str, allowed: tuple[str, ...]) -> str:
    """Policy: unknown values are rejected, never guessed or silently fixed.

    The message says when only the spaces or the upper/lower case are wrong (from Eric's
    version), so the user knows what to correct. The value is still rejected.
    """
    if value not in allowed:
        if value.strip() in allowed:
            raise ValueError(f"{name} has spaces before or after it, got {value!r}")
        matches = [choice for choice in allowed if choice.lower() == value.strip().lower()]
        if matches:
            raise ValueError(f"{name} has the wrong upper/lower case: write {matches[0]!r}, got {value!r}")
        raise ValueError(f"{name} must be one of {', '.join(allowed)}, got {value!r}")
    return value


def check_date(text: str) -> str:
    """The date must be a real day written as YYYY-MM-DD."""
    try:
        # fromisoformat also accepts "20260904" and "2026-W36-5", so check the shape too.
        if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", text):
            raise ValueError
        date.fromisoformat(text)
    except ValueError:
        raise ValueError(f"date must be a real day as YYYY-MM-DD, got {text!r}") from None
    return text


def check_month(text: str) -> str:
    """A year-month written as YYYY-MM."""
    try:
        check_date(f"{text}-01")
    except ValueError:
        raise ValueError(f"month must be YYYY-MM, got {text!r}") from None
    return text


CHECKS = {
    "id": check_id,
    "date": check_date,
    "kind": lambda text: check_choice("kind", text, KINDS),
    "category": lambda text: check_choice("category", text, CATEGORIES),
    "amount": check_amount,
    "currency": lambda text: check_choice("currency", text, CURRENCIES),
}


def make_transaction(row: dict[str, str]) -> Transaction:
    """Build a Transaction from text fields, stopping at the first problem."""
    return Transaction(**{field: CHECKS[field](row[field]) for field in FIELDS})


def row_problems(row: pd.Series) -> list[str]:
    """Every problem in one row of text, using the same checks as make_transaction."""
    if row["extra"]:
        # The values have moved sideways, so checking each field would only confuse.
        return ["more values than columns (decimal comma? write 12.50, not 12,50)"]
    problems = []
    for field in FIELDS:
        try:
            CHECKS[field](row[field])
        except ValueError as error:
            problems.append(str(error))
    return problems


def split_rows(table: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Separate valid rows from invalid ones, which get a "reason" column.

    Every row that shares an id is invalid: nothing says which one is right.
    """
    reasons = pd.Series([row_problems(row) for _, row in table.iterrows()], table.index, object)

    # keep=False marks all the repeated rows, not only the second one onwards.
    repeated = table[table["id"].ne("") & table["id"].duplicated(keep=False)]
    for value, group in repeated.groupby("id"):
        rows = ", ".join(str(number) for number in group.index)
        for number in group.index:
            reasons[number].append(f"duplicate id {value!r} (rows {rows})")

    is_valid = reasons.map(len).eq(0)
    fields = table[list(FIELDS)]
    invalid = fields[~is_valid].assign(reason=reasons[~is_valid].map("; ".join))
    return fields[is_valid], invalid
