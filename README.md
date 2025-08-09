# Plant Care Advisor - Rule-based Expert System

## Overview
This is a rule-based expert system implemented in Python that helps diagnose common plant health issues and provides care recommendations based on observed symptoms and environmental conditions.

## Features
- Diagnoses common plant health issues
- Provides specific care recommendations
- Handles multiple simultaneous issues
- Interactive command-line interface
- Easy to extend with additional rules

## Requirements
- Python 3.6 or higher
- No external dependencies required

## How to Run
1. Clone this repository or download the `plant_care_advisor.py` file
2. Open a terminal/command prompt
3. Navigate to the directory containing the file
4. Run the following command:
   ```
   python plant_care_advisor.py
   ```

## How It Works
The system uses a set of predefined rules (if-then conditions) to match user-provided symptoms with known plant health issues. Each rule consists of:
- A set of conditions (symptoms and environmental factors)
- A diagnosis
- A list of recommended actions

## Example Use Case
A user notices their plant has yellowing leaves and the soil is constantly wet. By inputting these symptoms, the system would:
1. Match the symptoms with the over-watering rule
2. Provide a diagnosis of "Over-watering"
3. Recommend actions like reducing watering frequency and improving drainage

## Extending the System
To add new rules, modify the `rules` list in the `PlantCareAdvisor` class. Each rule should have:
- `conditions`: A dictionary of symptom-value pairs
- `diagnosis`: A string describing the issue
- `recommendations`: A list of suggested actions

## Limitations
- Limited to the rules defined in the knowledge base
- Relies on accurate user input
- May not cover all possible plant health issues

## Future Improvements
- Add more specific plant type rules
- Include image recognition for symptom identification
- Create a web interface
- Add a database of common plants and their care requirements
