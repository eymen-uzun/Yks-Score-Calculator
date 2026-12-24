
YKS Predictor

A lightweight Python-based score and ranking estimator for the Turkish university entrance examination (YKS).
About the Project

I created this project to help students better understand their potential examination scores and approximate rankings based on their current performance.

The main goal is to make complex numerical information more accessible and help students evaluate their academic progress through a simple and practical tool.

This project combines my interests in mathematics, programming, data analysis, and practical problem-solving.
Features

    TYT score estimation

    AYT score estimation

    SAY, EA, SÖZ, and DİL score types

    Automatic OBP calculation

    Reduced OBP support

    Approximate ranking estimation

    Linear interpolation between data points

    Input validation

    Interactive command-line interface

    Support for correct and incorrect answer entry

    Historical ranking reference data

Technologies Used

    Python 3

    Standard Python Library

    Numerical Interpolation

    Mathematical Modelling

    Data Validation

How It Works

The program processes examination results and applies mathematical coefficients to estimate examination scores.

It then uses historical score and ranking reference data to estimate a student's potential ranking through linear interpolation.

The project is designed to provide approximate results rather than reproduce the official examination calculation system.
Installation and Usage

Clone the repository:

git clone https://github.com/eymen-uzun/Yks-Score-Calculator.git

Navigate to the project directory:

cd YOUR_REPOSITORY

Run the program:

python3 yks_predictor.py

No external dependencies are required.
Important Disclaimer

This project is an independent educational and experimental tool.

All calculated scores and rankings are approximate and may differ from official ÖSYM results. Examination coefficients, statistical distributions, and ranking data may change from year to year.

The project should not be used as a substitute for official examination results.
Version History
V2.0 — Improved Calculation Engine

    Refactored the code into reusable functions.

    Improved TYT and AYT score estimation.

    Added automatic and reduced OBP calculations.

    Updated ranking reference data.

    Improved linear interpolation.

    Added input validation.

    Added correct and incorrect answer entry.

    Improved overall code structure and maintainability.

    Clarified the limitations of estimated results.

V1.2 — Calculation Improvements

    Expanded AYT and university placement score calculations.

    Improved the calculation structure.

    Resolved Turkish character encoding issues.

V1.1 — AYT Integration

    Added AYT score estimation.

    Added preliminary ranking estimation.

    Extended the project beyond basic TYT calculations.

V1.0 — Initial Release

    Introduced basic TYT raw score estimation.

    Added initial ranking reference data.

    Implemented a simple command-line interface.

Future Improvements

    Year-specific data selection.

    Improved statistical modelling.

    CSV-based data storage.

    Automated testing.

    Graphical user interface.

    Interactive score and ranking visualisation.

    Historical data comparison.

    Improved documentation and data source transparency.

Motivation

This project started as a personal learning exercise and an attempt to solve a practical problem for my friends.

It represents my interest in understanding how mathematical concepts can be transformed into useful software. Rather than simply performing calculations, I wanted to build a tool that could make information easier to understand and use.
Author

Eymen Uzun

High school student interested in mathematics, computer science, Linux, and cybersecurity.
License

Not specified yet.
