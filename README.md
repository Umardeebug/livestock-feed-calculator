# Livestock Feed & Dosage Calculator
#### Video Demo: https://youtu.be/thmFMuMR1bk?si=pl73ZwYCX7Ennah8
#### Description:

My project is a lightweight, command-line utility designed to assist with daily veterinary and agricultural clinic operations. It calculates the precise daily dry matter feed requirements for various livestock species (specifically cattle, sheep, and goats) based on their body weight.

**Why I Built This**
In clinical agricultural environments, calculating feed rations manually can be repetitive and prone to human error. I designed this tool to streamline that process, ensuring quick, standardized outputs that can be instantly referenced during clinic hours.

**How It Works**
The user is prompted to input the animal type and its weight in kilograms. The program utilizes three core custom functions in `project.py` to handle the logic:

1. `parse_weight(weight_str)`: This function accepts the raw string input from the user and attempts to convert it into a float. If the user inputs a negative number, a zero, or alphabetical characters, the function raises a `ValueError`. This strict validation prevents the calculator from processing impossible weights.

2. `calculate_feed(weight, animal_type)`: This function handles the core biological calculations. It takes the validated weight and applies standard agricultural dry matter intake percentages—3% of body weight for cattle and goats, and 2.5% for sheep. The function returns the exact feed amount required, rounded to two decimal places for practical measurement.

3. `format_report(animal_type, weight, feed_amount)`: Once the math is complete, this function constructs a clean, easily readable text interface summarizing the results.

**Testing Strategy**
The `test_project.py` file uses the `pytest` framework to rigorously verify the program's logic. `test_parse_weight` ensures that negative inputs properly trigger errors. `test_calculate_feed` verifies the mathematical accuracy across all three supported animal types and ensures an unknown species raises an error. Finally, `test_format_report` checks that the strings are dynamically assembling the correct data points.

No external dependencies are required to run the core script, keeping the tool fast, portable, and reliable on any machine.
