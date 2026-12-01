#!/usr/bin/env python3
# Created By: Emmanuella Taiwo
# created on 20th november, 2026
# This program gets the user input temperature in celsius and converts it to fahrenheit


def fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def main():
    # Get the temperature in celsius from the user.
    celsius = float(input("Enter the temperature in Celsius: "))

    # Convert to fahrenheit.
    fahrenheit_temp = fahrenheit(celsius)

    # Display the result.
    print(f"The temperature in Fahrenheit is: {fahrenheit_temp:.2f}")


if __name__ == "__main__":
    main()
