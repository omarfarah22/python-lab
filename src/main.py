import sys 
sys.path.append('..') 
from src.utils import square, is_even, celsius_to_fahrenheit, greet 
 
def main(): 
    try: 
        name = input("Enter your name: ") 
        print(greet(name)) 
        num = float(input("Enter a number: ")) 
        print(f"Square: {square(num)}") 
        print(f"Is even? {is_even(num)}") 
        print(f"Fahrenheit equivalent: {celsius_to_fahrenheit(num):.2f}") 
    except ValueError: 
        print("Please enter a valid number.") 
 
if __name__ == "__main__": 
    main() 
