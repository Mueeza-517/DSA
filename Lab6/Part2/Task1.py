# -*- coding: utf-8 -*-
"""
Created on Thu Oct 23 16:02:29 2025

@author: User
"""

class Stack:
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

def reverse_words(sentence):
    stack = Stack()
    current_word = ""
    reversed_sentence = ""
    
    # Traverse character by character
    for char in sentence:
        if char != ' ':
            current_word += char
        else:
            if current_word:
                stack.push(current_word)
                current_word = ""
    
    # Push the last word if exists
    if current_word:
        stack.push(current_word)
    
    # Pop words from stack to reverse the sentence
    while not stack.is_empty():
        reversed_sentence += stack.pop()
        if not stack.is_empty():
            reversed_sentence += " "
    
    return reversed_sentence

# Test the reverse words function
def test_reverse_words():
    input_sentence = "I am from University of Engineering and Technology Lahore"
    output_sentence = reverse_words(input_sentence)
    
    print("Input:", input_sentence)
    print("Output:", output_sentence)

test_reverse_words()