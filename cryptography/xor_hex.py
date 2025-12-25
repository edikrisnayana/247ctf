#!/usr/bin/env python3
import sys

def xor_hex_strings(hex1, hex2):
    """
    XOR two hex strings together.
    
    Args:
        hex1: First hex string
        hex2: Second hex string
    
    Returns:
        Hex string result of XOR operation
    """
    # Remove any whitespace and convert to lowercase
    hex1 = hex1.strip().lower().replace(' ', '').replace('0x', '')
    hex2 = hex2.strip().lower().replace(' ', '').replace('0x', '')
    
    # Convert hex strings to bytes
    try:
        bytes1 = bytes.fromhex(hex1)
        bytes2 = bytes.fromhex(hex2)
    except ValueError as e:
        raise ValueError(f"Invalid hex string: {e}")
    
    # Handle different lengths by padding with zeros
    max_len = max(len(bytes1), len(bytes2))
    bytes1 = bytes1.ljust(max_len, b'\x00')
    bytes2 = bytes2.ljust(max_len, b'\x00')
    
    # XOR byte by byte
    result = bytes(a ^ b for a, b in zip(bytes1, bytes2))
    
    # Convert back to hex string
    return result.hex()

def main():
    if len(sys.argv) == 3:
        # Command line arguments provided
        hex1 = sys.argv[1]
        hex2 = sys.argv[2]
    elif len(sys.argv) == 1:
        # Interactive mode
        hex1 = input("Enter first hex string: ")
        hex2 = input("Enter second hex string: ")
    else:
        print("Usage: python3 xor_hex.py [hex1] [hex2]")
        print("   or: python3 xor_hex.py  (for interactive mode)")
        sys.exit(1)
    
    try:
        result = xor_hex_strings(hex1, hex2)
        print(f"Result: {result}")
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()

