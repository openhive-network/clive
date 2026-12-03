from __future__ import annotations

import re
from typing import Final

REDACTED_PLACEHOLDER: Final[str] = "<redacted-private-key>"

# Same shape scripts/check_for_private_key_or_password_logging.bash flags (WIF private keys are 51 base58 chars).
_PRIVATE_KEY_SHAPED: Final[re.Pattern[str]] = re.compile(r"\b[1-9A-Za-z]{51}\b")


def redact_private_keys(text: str) -> str:
    """
    Replace every private-key-shaped token in the text, so it can be logged.

    Args:
        text: Text that may contain private keys, e.g. a CLI command line.

    Returns:
        The text with each private-key-shaped token replaced by `REDACTED_PLACEHOLDER`.
    """
    return _PRIVATE_KEY_SHAPED.sub(REDACTED_PLACEHOLDER, text)
