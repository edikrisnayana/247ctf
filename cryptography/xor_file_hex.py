#!/usr/bin/env python3
"""
XOR a file with a hex string.

Usage:
    python3 xor_file_hex.py <input_file> <hex_string> [output_file]
    
If output_file is not specified, the result is written to stdout.
"""

import sys
import os

def xor_file_with_hex(input_file, hex_string, output_file=None):
    """
    XOR a file's contents with a hex string.
    
    Args:
        input_file: Path to the input file
        hex_string: Hex string to XOR with (will be repeated if needed)
        output_file: Optional path to output file. If None, writes to stdout.
    
    Returns:
        None (writes to file or stdout)
    """
    # Validate input file exists
    if not os.path.exists(input_file):
        raise FileNotFoundError(f"Input file not found: {input_file}")
    
    # Clean and validate hex string
    hex_string = hex_string.strip().lower().replace(' ', '').replace('0x', '')
    if not hex_string:
        raise ValueError("Hex string cannot be empty")
    
    try:
        key_bytes = bytes.fromhex(hex_string)
    except ValueError as e:
        raise ValueError(f"Invalid hex string: {e}")
    
    if not key_bytes:
        raise ValueError("Hex string must contain at least one byte")
    
    # Read input file
    try:
        with open(input_file, 'rb') as f:
            file_data = f.read()
    except IOError as e:
        raise IOError(f"Error reading input file: {e}")
    
    # XOR file data with key (repeating key if necessary)
    result = bytearray()
    for i, byte in enumerate(file_data):
        key_byte = key_bytes[i % len(key_bytes)]
        result.append(byte ^ key_byte)
    
    # Write output
    if output_file:
        try:
            with open(output_file, 'wb') as f:
                f.write(result)
            print(f"XOR result written to: {output_file}", file=sys.stderr)
        except IOError as e:
            raise IOError(f"Error writing output file: {e}")
    else:
        # Write to stdout (binary mode)
        sys.stdout.buffer.write(result)

def main():
    if len(sys.argv) < 3 or len(sys.argv) > 4:
        print("Usage: python3 xor_file_hex.py <input_file> <hex_string> [output_file]", file=sys.stderr)
        print("", file=sys.stderr)
        print("Examples:", file=sys.stderr)
        print("  python3 xor_file_hex.py data.bin 4142", file=sys.stderr)
        print("  python3 xor_file_hex.py data.bin 4142 output.bin", file=sys.stderr)
        print("  python3 xor_file_hex.py data.bin '41 42'", file=sys.stderr)
        sys.exit(1)
    
    input_file = sys.argv[1]
    hex_string = sys.argv[2]
    output_file = sys.argv[3] if len(sys.argv) == 4 else None
    
    try:
        xor_file_with_hex(input_file, hex_string, output_file)
    except (FileNotFoundError, ValueError, IOError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()

