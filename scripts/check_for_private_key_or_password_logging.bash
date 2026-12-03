#!/bin/bash

set -euo pipefail

function find_password_private_keys() {
     local exclude_patterns=(
        "Problem occurred during communication with"
        "CI_"
        "clive_local_tools"
        # Wrong-password error messages (beekeeper's and clive CLI's): they name a password but hold none.
        "given password is invalid for"
        "Password for profile .* is incorrect"
    )

    find . -path "*/clive/*/latest.log" -print0 |
    xargs -0 --no-run-if-empty \
    grep --with-filename --line-number --ignore-case --word-regexp  --extended-regexp \
        '(pass(word)?|[123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz]{51})' |
    grep --invert-match --extended-regexp "$(IFS='|'; echo "${exclude_patterns[*]}")" || true
}

occurrences=$(find_password_private_keys)
amount_of_occurrences=$(printf '%s' "${occurrences}" | grep --count '' || true)
if [[ "${amount_of_occurrences}" -ne 0 ]]; then
    echo "Error: Found ${amount_of_occurrences} occurrences of private key or password"
    echo "${occurrences}"
    exit 1
fi;

echo "Ok: No sensitive data found in clive logs."
exit 0
