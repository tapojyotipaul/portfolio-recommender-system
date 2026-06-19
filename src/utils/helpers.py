"""Helper utilities and common functions."""

from typing import Dict, List, Optional, Any
from decimal import Decimal, ROUND_HALF_UP


def format_currency(value: float, currency: str = "USD") -> str:
    """Format value as currency.

    Args:
        value: Numeric value
        currency: Currency code

    Returns:
        Formatted currency string
    """
    currency_symbols = {
        "USD": "$",
        "EUR": "€",
        "GBP": "£",
        "JPY": "¥",
    }
    symbol = currency_symbols.get(currency, currency)
    return f"{symbol}{value:,.2f}"


def format_percentage(value: float, decimals: int = 2) -> str:
    """Format value as percentage.

    Args:
        value: Numeric value (0-1 or 0-100)
        decimals: Decimal places

    Returns:
        Formatted percentage string
    """
    if value <= 1:
        value *= 100
    return f"{value:.{decimals}f}%"


def format_number(value: float, decimals: int = 2) -> str:
    """Format number with decimals.

    Args:
        value: Numeric value
        decimals: Decimal places

    Returns:
        Formatted number string
    """
    return f"{value:,.{decimals}f}"


def round_decimal(value: float, decimals: int = 2) -> float:
    """Round decimal value.

    Args:
        value: Value to round
        decimals: Number of decimals

    Returns:
        Rounded value
    """
    quantize_str = "0." + "0" * decimals
    return float(
        Decimal(str(value)).quantize(Decimal(quantize_str), rounding=ROUND_HALF_UP)
    )


def calculate_percentage_change(old: float, new: float) -> float:
    """Calculate percentage change.

    Args:
        old: Original value
        new: New value

    Returns:
        Percentage change
    """
    if old == 0:
        return 0.0
    return round_decimal((new - old) / old * 100, 2)


def get_percentage_of(part: float, whole: float) -> float:
    """Calculate what percentage part is of whole.

    Args:
        part: Part value
        whole: Whole value

    Returns:
        Percentage
    """
    if whole == 0:
        return 0.0
    return round_decimal((part / whole) * 100, 2)


def merge_dicts(dict1: Dict, dict2: Dict, overwrite: bool = True) -> Dict:
    """Merge two dictionaries.

    Args:
        dict1: First dictionary
        dict2: Second dictionary
        overwrite: Whether dict2 values overwrite dict1

    Returns:
        Merged dictionary
    """
    result = dict1.copy()
    if overwrite:
        result.update(dict2)
    else:
        for key, value in dict2.items():
            if key not in result:
                result[key] = value
    return result


def flatten_dict(d: Dict, parent_key: str = "", sep: str = ".") -> Dict:
    """Flatten nested dictionary.

    Args:
        d: Dictionary to flatten
        parent_key: Parent key prefix
        sep: Separator for nested keys

    Returns:
        Flattened dictionary
    """
    items: List[tuple] = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)


def validate_range(value: float, min_val: float, max_val: float) -> bool:
    """Validate value is within range.

    Args:
        value: Value to validate
        min_val: Minimum value
        max_val: Maximum value

    Returns:
        True if value is in range
    """
    return min_val <= value <= max_val


def clamp(value: float, min_val: float, max_val: float) -> float:
    """Clamp value between min and max.

    Args:
        value: Value to clamp
        min_val: Minimum value
        max_val: Maximum value

    Returns:
        Clamped value
    """
    return max(min_val, min(value, max_val))


def safe_divide(numerator: float, denominator: float, default: float = 0.0) -> float:
    """Safely divide two numbers.

    Args:
        numerator: Numerator
        denominator: Denominator
        default: Default value if denominator is 0

    Returns:
        Division result or default
    """
    if denominator == 0:
        return default
    return numerator / denominator


def get_nested(d: Dict, keys: List[str], default: Any = None) -> Any:
    """Get nested value from dictionary.

    Args:
        d: Dictionary
        keys: List of keys representing path
        default: Default value if not found

    Returns:
        Value at path or default
    """
    value = d
    for key in keys:
        if isinstance(value, dict):
            value = value.get(key)
        else:
            return default
    return value if value is not None else default
