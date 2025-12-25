#!/usr/bin/env python3
import socket
import re

host = "<host>"
port = "<port>"

def parse_and_solve_question(text):
    """Parse a question like 'What is the answer to 176 + 135?' and return the answer."""
    # Pattern to match: "What is the answer to <num1> <operator> <num2>?"
    pattern = r"What is the answer to (\d+)\s*([+\-*/])\s*(\d+)\?"
    match = re.search(pattern, text)
    
    if match:
        num1 = int(match.group(1))
        operator = match.group(2)
        num2 = int(match.group(3))
        
        if operator == '+':
            answer = num1 + num2
        elif operator == '-':
            answer = num1 - num2
        elif operator == '*':
            answer = num1 * num2
        elif operator == '/':
            answer = num1 / num2
        else:
            return None
        
        return answer
    return None

try:
    # Create socket and connect to server
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((host, port))
    
    while True:
        # Receive and print response
        response = sock.recv(1024)
        if not response:
            break
        
        response_text = response.decode('utf-8', errors='ignore')
        print(f"{response_text}")
        
        # Check if the response contains a math question
        answer = parse_and_solve_question(response_text)
        
        if answer is not None:
            print(f"Calculated answer: {answer}")
            sock.send((str(int(answer)) + '\r\n').encode())
        else:
            # If no question detected, break the loop
            break
    
    # Close the connection
    sock.close()
    
except Exception as e:
    print(f"Error connecting to server: {e}")

