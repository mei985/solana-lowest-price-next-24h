"""Predict Solana's lowest price in the next 24 hours.

Outputs a single prediction line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it.
"""

import os

PREDICTION = (
    "SOL lowest in the next 24 hours: $58.45 — SOL is drifting below $60 "
    "with weak momentum, so a retest of the recent $58.50 support looks likely."
)


MAX_LENGTH = 200


def validate_prediction(line: str) -> None:
    """Check a prediction line is non-empty and under MAX_LENGTH chars."""
    if not line:
        raise ValueError("prediction line must not be empty")
    if len(line) >= MAX_LENGTH:
        raise ValueError(
            f"prediction line must be under {MAX_LENGTH} characters, "
            f"got {len(line)}"
        )


def main() -> None:
    validate_prediction(PREDICTION)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR may be a directory or a full file path.
    if output_dir.endswith(".txt"):
        output_path = output_dir
        directory = os.path.dirname(output_path) or "."
    else:
        directory = output_dir
        output_path = os.path.join(directory, "entry.txt")

    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(PREDICTION + "\n")

    print(PREDICTION)


if __name__ == "__main__":
    main()
