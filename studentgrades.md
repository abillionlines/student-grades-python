# Student Grades Tracker 🎓

A Python program demonstrating core Object-Oriented Programming (OOP) principles and various built-in data structures.

## Overview

This program models a `Student` entity to track and manage student grades. It serves as a practical demonstration of how to combine fundamental Python features—ranging from class creation to data validation—into a single, cohesive script.

## Core Concepts Demonstrated ✨

- **Object-Oriented Programming (OOP)**:
  - Class definition (`Student`).
  - Instance attributes (`name`, `email`, `grades`).
  - Instance methods (`add_grade`, `avg_grades`, `display_info`).
- **Python Data Structures**:
  - **Lists**: Storing, appending, accessing (first and last elements), and popping grades.
  - **Dictionaries**: Mapping student emails as unique keys to their `Student` objects for fast lookups.
  - **Sets**: Extracting a collection of strictly unique grades across all students.
  - **Tuples**: Demonstrating immutability and capturing `TypeError` exceptions.
- **Regular Expressions (Regex)**: Using the built-in `re` module to strictly validate standard `.com` email formats.
- **Generators**: Efficiently iterating through dictionaries and lists to count how many grades are above a 90.

## File Structure

- `studentgrades.py`: The main Python script containing the class definition, object instantiation, and data demonstrations.

## How to Run

Ensure you have Python installed on your machine. Open your terminal, navigate to the folder containing the project, and run:

```bash
python studentgrades.py
```
