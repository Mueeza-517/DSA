# -*- coding: utf-8 -*-
"""
Created on Thu Oct 23 16:07:12 2025

@author: User
"""

class CalculatorStack:
    def __init__(self):
        self.items = []
    
    def push(self, item):
        self.items.append(item)
    
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def is_empty(self):
        return len(self.items) == 0
    
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def __str__(self):
        return str(self.items)

def basic_calculator():
    stack = CalculatorStack()
    
    print("Post-fix Calculator")
    print("Enter integers, operators (+, -, *, /, %), or special commands (?, ^, !)")
    print("Special commands:")
    print("  ? - Print stack")
    print("  ^ - Pop and print top element")
    print("  ! - Exit program")
    
    while True:
        try:
            user_input = input("\nEnter input: ").strip()
            
            if user_input == "!":
                print("Exiting calculator...")
                break
            
            elif user_input == "?":
                print("Current stack:", stack)
            
            elif user_input == "^":
                if stack.is_empty():
                    print("Stack is empty!")
                else:
                    top_element = stack.pop()
                    print("Popped element:", top_element)
            
            # Check if input is an integer
            elif user_input.lstrip('-').isdigit():
                stack.push(int(user_input))
            
            # Check if input is an operator
            elif user_input in ['+', '-', '*', '/', '%']:
                if len(stack.items) < 2:
                    print("Error: Not enough operands for operation")
                    continue
                
                b = stack.pop()
                a = stack.pop()
                
                try:
                    if user_input == '+':
                        result = a + b
                    elif user_input == '-':
                        result = a - b
                    elif user_input == '*':
                        result = a * b
                    elif user_input == '/':
                        if b == 0:
                            print("Error: Division by zero")
                            stack.push(a)
                            stack.push(b)
                            continue
                        result = a // b  # Integer division
                    elif user_input == '%':
                        if b == 0:
                            print("Error: Modulo by zero")
                            stack.push(a)
                            stack.push(b)
                            continue
                        result = a % b
                    
                    stack.push(result)
                    print(f"Operation: {a} {user_input} {b} = {result}")
                
                except Exception as e:
                    print(f"Error during operation: {e}")
                    stack.push(a)
                    stack.push(b)
            
            else:
                print("Error: Invalid input. Please enter a valid integer, operator, or command.")
        
        except EOFError:
            print("\nExiting calculator...")
            break
        except KeyboardInterrupt:
            print("\nExiting calculator...")
            break
        except Exception as e:
            print(f"Unexpected error: {e}")

# Test the calculator
def test_calculator():
    print("Testing Calculator with example: 3 4 + 2 *")
    stack = CalculatorStack()
    
    # Example: 3 4 + 2 * should result in 14
    test_inputs = ['3', '4', '+', '2', '*']
    
    for inp in test_inputs:
        print(f"\nInput: {inp}")
        
        if inp.isdigit() or (inp[0] == '-' and inp[1:].isdigit()):
            stack.push(int(inp))
            print(f"Pushed {inp}. Stack: {stack}")
        
        elif inp in ['+', '-', '*', '/', '%']:
            if len(stack.items) >= 2:
                b = stack.pop()
                a = stack.pop()
                
                if inp == '+':
                    result = a + b
                elif inp == '-':
                    result = a - b
                elif inp == '*':
                    result = a * b
                elif inp == '/':
                    result = a // b
                elif inp == '%':
                    result = a % b
                
                stack.push(result)
                print(f"Operation: {a} {inp} {b} = {result}")
                print(f"Stack: {stack}")
    
    print(f"\nFinal result: {stack.pop()}")

if __name__ == "__main__":
    choice = input("Enter '1' for interactive calculator or '2' for test: ")
    if choice == '1':
        basic_calculator()
    else:
        test_calculator()