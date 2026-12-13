"""Independent decimal check of prefixed quantities, following parse-si-unit.ts."""

import re
from decimal import Decimal, localcontext

DESCRIPTION = (
    "Compare two parseSiUnit tokens as exact decimal quantities. Both must use "
    "the same implicit unit. Explain prefix and scale differences before rounding."
)
TOKEN = {"type": "string", "minLength": 1, "maxLength": 64}
SCHEMA = {
    "type": "object", "properties": {"reference": TOKEN, "candidate": TOKEN},
    "required": ["reference", "candidate"], "additionalProperties": False,
}
EXAMPLE = {"reference": "4.7m", "candidate": "4.7M"}

# Match get-si-prefix-multiplier.ts, including both Unicode forms of micro.
POWERS = {"T": 12, "G": 9, "M": 6, "k": 3, "K": 3, "": 0, "m": -3,
          "u": -6, "μ": -6, "µ": -6, "n": -9, "p": -12, "f": -15}
SYNTAX = re.compile(r"([+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]{1,3})?)(.?)")


def analyse(data: dict) -> dict:
    details = {}
    values = {}
    with localcontext() as context:
        context.prec = TOKEN["maxLength"]
        for key in ("reference", "candidate"):
            match = SYNTAX.fullmatch(data[key].strip())
            if not match or match[2] not in POWERS:
                return {"equivalent": None, "invalid_field": key,
                        "review": "Use a numeric token and optional SI prefix only. "
                                  "Limit the exponent to three digits."}
            power = POWERS[match[2]]
            values[key] = Decimal(match[1]).scaleb(power)
            details[key] = {"prefix": match[2], "power": power, "decimal": str(values[key])}
    return {
        "equivalent": values["reference"] == values["candidate"],
        "prefix_power_difference": details["candidate"]["power"] - details["reference"]["power"],
        "tokens": details,
        "review": "Check prefix case and rounding if the values differ. "
                  "Exact decimal comparison does not simulate JavaScript number precision.",
    }
