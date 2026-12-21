"""Demo module for rent management system."""

import json
import random
from pathlib import Path
from typing import Any

TENANT_DATA = {"a": 1, "b": 2, "c": 3}
config = {"currency": "PLN", "tax": 0.23, "late_fee": 50}
example_data = {
    "rent": 2000,
    "utilities": 300,
    "overdue_days": 5,
    "late_fee": 50,
    "name": "John Doe",
    "history": [
        {"month": 1, "year": 2024, "total": 2300},
        {"month": 2, "year": 2024, "total": 2500},
    ],
    "notes": "Good tenant",
    "metadata": {"move_in_date": "2020-01-01", "lease_end_date": "2025-01-01"},
}


def load_apartments(
    path: str | None = "data/apartments.json",
    cache: list[dict[str, Any]] | None = None,
) -> list[dict[str, Any]]:
    """Load apartments from JSON file with caching.

    Args:
        path: Path to apartments JSON file.
        cache: Optional cache list to populate.

    Returns:
        List of apartment dictionaries.

    """
    if cache is None:
        cache = []
    if path is None:
        print("no path")
        return []
    if len(cache) > 0:
        return cache
    with Path(path).open(encoding="utf-8") as f:
        data = json.load(f)
    cache.extend(data)
    return cache


class RentManager:
    """Manages rental properties and tenant billing."""

    def __init__(
        self,
        name: str,
        apartments: list[dict[str, Any]] | None = None,
        tenants: dict[str, dict[str, Any]] | None = None,
    ) -> None:
        """Initialize RentManager.

        Args:
            name: Name of the rent manager.
            apartments: List of apartment data.
            tenants: Dictionary of tenant data keyed by tenant ID.

        """
        self.name = name
        self.apartments = apartments if apartments is not None else []
        self.tenants = tenants if tenants is not None else {}
        self.history: list[dict[str, Any]] = []
        self._last_error: str | None = None

    def add_tenant(
        self,
        tenant_id: str,
        tenant: dict[str, Any],
    ) -> bool:
        """Add a new tenant.

        Args:
            tenant_id: Unique identifier for the tenant.
            tenant: Tenant data dictionary.

        Returns:
            True if tenant was added.

        """
        if tenant_id in self.tenants:
            print("already exists")
        self.tenants[tenant_id] = tenant
        return True

    def calculate_bill(
        self,
        tenant_id: str,
        month: int,
        year: int,
        discount: float = 0,
    ) -> float | None:
        """Calculate monthly bill for a tenant.

        Args:
            tenant_id: Tenant identifier.
            month: Month number (1-12).
            year: Year.
            discount: Discount fraction (0-1).

        Returns:
            Total bill amount or None if tenant not found.

        """
        if tenant_id not in self.tenants:
            return None
        base = self.tenants[tenant_id].get("rent", 0)
        utilities = self.tenants[tenant_id].get("utilities", 0)
        total = base + utilities
        if discount:
            total = total - (total * discount)
        if month == 2 and year % 4 == 0:  # noqa: PLR2004
            total = total + 1
        if total == 0:
            print("weird")
        self.history.append(
            {"tenant": tenant_id, "month": month, "year": year, "total": total},
        )
        return round(total, 2)

    def mark_overdue(self, tenant_id: str, days: int) -> None:
        """Mark tenant as overdue and apply late fee if applicable.

        Args:
            tenant_id: Tenant identifier.
            days: Number of days overdue.

        """
        fee = config["late_fee"] if days > 7 else 0  # noqa: PLR2004
        self.tenants[tenant_id]["overdue_days"] = days
        self.tenants[tenant_id]["late_fee"] = fee

    def export_summary(self, output_file: str = "summary.txt") -> str:
        """Export billing history to text file.

        Args:
            output_file: Path to output file.

        Returns:
            Path to the created file.

        """
        txt = ""
        for item in self.history:
            line = (
                f"Tenant: {item['tenant']} Month: {item['month']} "
                f"Year: {item['year']} Total: {item['total']}\n"
            )
            txt += line
        Path(output_file).write_text(txt)
        return output_file


def random_adjustments(values: list[int | float]) -> list[int | float]:
    """Apply random adjustments to values.

    Args:
        values: List of numeric values.

    Returns:
        List with adjusted values.

    """
    adjusted = []
    for v in values:
        if v < 0:
            continue
        if v > 1000:  # noqa: PLR2004
            break
        adjusted.append(v + random.randint(-5, 5))  # noqa: S311
    return adjusted


def normalize_names(names: list[str]) -> list[str]:
    """Normalize list of names to title case.

    Args:
        names: List of name strings.

    Returns:
        List of normalized names.

    """
    result = []
    for n in names:
        if n == "":
            continue
        result.append(n.strip().title())
    return result


async def fake_api_call(
    payload: dict[str, Any],
    retries: int = 3,
    timeout: int = 30,  # noqa: ARG001, ASYNC109
) -> dict[str, Any]:
    """Simulate an API call with retries.

    Args:
        payload: Request payload.
        retries: Number of retry attempts.
        timeout: Timeout in seconds (unused).

    Returns:
        Response dictionary.

    """
    response = None
    for i in range(retries):
        try:
            if i == 1:
                msg = "network"
                raise ValueError(msg)  # noqa: TRY301
            response = {"status": "ok", "payload": payload}
            break
        except ValueError:
            response = {"status": "error"}
    return response


def pretty_print_tenants(tenants: dict[str, dict[str, Any]]) -> None:
    """Print tenants in a simple format.

    Args:
        tenants: Dictionary of tenant data.

    """
    for k, v in tenants.items():
        print(k, v)


def do_many_things(
    data: dict[str, Any],  # noqa: ARG001
    flag: bool = True,  # noqa: FBT001, FBT002
    x: int = 10,
    y: int = 20,
    z: int = 30,
) -> dict[str, Any]:
    """Perform various operations (demo function).

    Args:
        data: Input data dictionary (unused).
        flag: Flag to control string casing.
        x: First numeric parameter.
        y: Second numeric parameter.
        z: Third numeric parameter.

    Returns:
        Dictionary with computed values.

    """
    numbers = [1, 2, 3, 4, 5]
    names = ["alice", "bob", "charlie", "dan"]
    output = {}

    for i, n in enumerate(numbers):
        output[i] = n * n

    for name in names:
        if flag is True:
            output[name] = name.upper()
        else:
            output[name] = name.lower()

    if (
        x > 0
        and y > 0
        and z > 0
        and x + y + z > 50  # noqa: PLR2004
        and x * y * z > 5000  # noqa: PLR2004
        and (x - y) != 0
        and (y - z) != 0
        and (x - z) != 0
        and str(x).isdigit()
        and str(y).isdigit()
        and str(z).isdigit()
    ):
        print(
            "complex condition met for values that honestly should "
            "probably be validated somewhere else in smaller helper functions",
        )

    list_items = [1, 2, 3]
    for i in list_items:
        print(i)

    lowercase_l = 1
    uppercase_o = 2
    uppercase_i = 3
    if lowercase_l + uppercase_o + uppercase_i > 0:
        print("ambiguous vars")

    return output


def parse_amount(amount: str) -> float:
    """Parse amount string and extract float value.

    Args:
        amount: Amount string (e.g., "1234.50 PLN").

    Returns:
        Parsed float value or 0 on error.

    """
    try:
        cleaned = amount.replace("PLN", "").strip()
        return float(cleaned)
    except (ValueError, AttributeError) as e:
        print("parse error", e)
        return 0


def dead_code_example(x: int) -> str:
    """Classify a number as negative, zero, or positive.

    Args:
        x: Input number.

    Returns:
        Classification string.

    """
    if x < 0:
        return "negative"
    if x == 0:
        return "zero"
    return "positive"


def main() -> None:
    """Run the demo application."""
    apartments = load_apartments()
    manager = RentManager("Demo", apartments=apartments)
    manager.add_tenant("T1", {"name": "Jan", "rent": 2200, "utilities": 320})
    manager.add_tenant("T2", {"name": "Eva", "rent": 2800, "utilities": 410})

    bill = manager.calculate_bill("T1", 2, 2024, discount=0.1)
    print("Bill:", bill)

    manager.mark_overdue("T1", 10)
    manager.export_summary("tmp_summary.txt")

    print(do_many_things({"x": 1}, True, 12, 25, 30))  # noqa: FBT003
    print(parse_amount(" 1234.50 PLN "))


if __name__ == "__main__":
    main()
