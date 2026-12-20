#!/usr/bin/env python3
"""Out-of-office auto-reply entry for make.fun bounty.

Writes exactly one line (plus trailing newline) to $OUTPUT_DIR/entry.txt
or /output/entry.txt if OUTPUT_DIR is not set.
Validates: non-empty, single line, <=200 characters.
"""

import os
import sys


def get_output_path() -> str:
    """Return the path to write entry.txt to."""
    output_dir = os.environ.get("OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    return "/output/entry.txt"


def validate(text: str) -> None:
    """Validate the text meets all requirements. Raises ValueError on failure."""
    if not text or not text.strip():
        raise ValueError("Text must be non-empty and contain non-whitespace characters")
    
    # Check for newlines (must be exactly one line)
    if "\n" in text or "\r" in text:
        raise ValueError("Text must be a single line (no newlines)")
    
    # Check length limit (200 characters max)
    if len(text) > 200:
        raise ValueError(f"Text exceeds 200 characters ({len(text)} chars)")


def main() -> int:
    """Write the auto-reply to the output file."""
    # The winning auto-reply from tournament scoring
    reply = (
        "I'm out of office. My inbox is now supervised by a houseplant: "
        "no authority, excellent boundaries."
    )
    
    # Validate before writing
    try:
        validate(reply)
    except ValueError as e:
        print(f"Validation error: {e}", file=sys.stderr)
        return 1
    
    # Determine output path and ensure directory exists
    output_path = get_output_path()
    output_dir = os.path.dirname(output_path)
    
    try:
        os.makedirs(output_dir, exist_ok=True)
        
        # Write with explicit UTF-8 encoding and trailing newline
        with open(output_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(reply + "\n")
        
        print(f"Wrote {len(reply)} characters to {output_path}")
        return 0
        
    except OSError as e:
        print(f"Failed to write output: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
