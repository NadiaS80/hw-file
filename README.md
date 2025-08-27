# Culinary Recipes & File Organizer 🥘📂

This small Python project is a homework assignment that works with recipe files and general text file management. It's designed to practice reading, processing, and organizing information efficiently.

## Project Goal 🎯
The main purpose of this project is to handle files in Python, organize data from recipes into a structured format, and automate some repetitive tasks like generating shopping lists or merging multiple files. It's a practical way to combine programming logic, data structuring, and file operations in one project.

## What’s Inside

### 1. Cookbook Reader
- **Function:** `get_cook_book(file_path)`
- **What it does:** Reads a recipe file and turns it into a dictionary.
- **How it works:** 
  - Each dish is a key.
  - Ingredients are stored as a list of dictionaries with `ingredient_name`, `quantity`, and `measure`.
  - Can handle multiple dishes in one file.

### 2. Shopping List Generator
- **Function:** `get_shop_list_by_dishes(dishes, person_count)`
- **What it does:** Calculates how much of each ingredient you need based on the dishes and number of servings.
- **Cool part:** It sums up repeated ingredients across dishes and gives you the total amount needed for cooking.

### 3. File Merger
- **Functions:** `union(info1, info2, info3, new_file0)` and `union_extended(new_file0, *args)`
- **What it does:** Combines multiple text files into one.
- **Special touch:** 
  - Sorts files by the number of lines (smallest first).
  - Each file’s content is preceded by its name and line count.
  - Supports any number of files with the extended version.

## Why This Project is Useful 💡
- Teaches structured data handling in Python.
- Practices file reading and writing efficiently.
- Shows how to aggregate and process information automatically.
- A solid exercise for anyone learning Python and working with real-world text data.
