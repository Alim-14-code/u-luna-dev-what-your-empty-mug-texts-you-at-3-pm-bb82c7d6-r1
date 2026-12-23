#!/usr/bin/env python3
import os
import sys

def main():
    # Determine output directory
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    
    # The entry line - 156 characters
    line = "Water bottle topped off at 2:47. Phone charged to 100% at 2:52. Pen refilled at 2:58. Only thing still running on this morning's coffee: me. Bold hierarchy."
    
    # Assertions
    assert 1 <= len(line) <= 160, f"Line length {len(line)} not in 1-160 range"
    assert "\n" not in line, "Line contains newline"
    
    # Create output directory if needed
    os.makedirs(output_dir, exist_ok=True)
    
    # Write entry.txt
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    
    print(f"Wrote {len(line)} chars to {output_path}")

if __name__ == "__main__":
    main()