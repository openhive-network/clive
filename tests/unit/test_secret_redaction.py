from __future__ import annotations

from typing import Final

from clive_local_tools.cli.secret_redaction import REDACTED_PLACEHOLDER, redact_private_keys

PRIVATE_KEY: Final[str] = "5KTNAYSHVzhnVPrwHpKhc5QqNQt6aW8JsrMT7T4hyrKydzYvYik"


def test_private_key_in_command_line_is_redacted() -> None:
    # ARRANGE
    command = f"clive process transfer --from=alice --to=bob --memo={PRIVATE_KEY} --amount=1.000 HIVE"

    # ACT
    redacted = redact_private_keys(command)

    # ASSERT
    assert redacted == (
        f"clive process transfer --from=alice --to=bob --memo={REDACTED_PLACEHOLDER} --amount=1.000 HIVE"
    )


def test_every_private_key_in_command_repr_is_redacted() -> None:
    # ARRANGE
    command = f"Executing command ['configure', 'key', 'add', '--key={PRIVATE_KEY}', '--memo={PRIVATE_KEY}']."
    expected_redactions: Final[int] = 2

    # ACT
    redacted = redact_private_keys(command)

    # ASSERT
    assert PRIVATE_KEY not in redacted
    assert redacted.count(REDACTED_PLACEHOLDER) == expected_redactions


def test_public_key_and_shorter_tokens_are_kept() -> None:
    # ARRANGE
    public_key = "STM6vJmrwaX5TjgTS9dPH8KsArso5m91fVodJvv91j7G765wqcNM9"
    command = f"clive configure key remove --key={public_key} --sign-with=alice_key"

    # ACT
    redacted = redact_private_keys(command)

    # ASSERT
    assert redacted == command
