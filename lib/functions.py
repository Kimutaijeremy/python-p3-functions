#!/usr/bin/env python3

def greet_programmer():
    """Takes no arguments and prints 'Hello, programmer!'"""
    print("Hello, programmer!")

def greet(name):
    """Takes one argument (name) and prints 'Hello, name!'"""
    print(f"Hello, {name}!")

def greet_with_default(name="programmer"):
    """Takes one argument with a default value and prints greeting"""
    print(f"Hello, {name}!")

def add(num1, num2):
    """Takes two numbers and returns their sum"""
    return num1 + num2

def halve(number):
    """Takes one number and returns it divided by 2"""
    return number / 2
