# Python Mini Project 1
# Scenario: Stock Data Entry and Analysis Tool
"""Objective: Create a Python script that will involve taking manual input for stock prices
over a week and will calculate the average price. It should also demonstrate variable declaration,
user input, and basic arithmetic using Python types."""
day_01 = int(input("Enter the Price of Day 01"))
day_02 = int(input("Enter the Price of Day 02"))
day_03 = int(input("Enter the Price of Day 03"))
day_04 = int(input("Enter the Price of Day 04"))
day_05 = int(input("Enter the Price of Day 05"))
average = (day_01 + day_02 + day_03 + day_04 + day_05) / 5
print("Average Price over the Week is :", average,"$")

