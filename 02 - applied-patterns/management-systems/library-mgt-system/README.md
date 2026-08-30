# Library Management System

A simple console-based Python project for managing books, members, and borrowing records in a library. It follows a layered design with separate modules for core exceptions, domain services, repositories, and a CLI-based interface.

## Features

- Add, update, view, and remove books
- Register and manage library members
- Borrow and return books
- Track active loans and overdue books
- Handle validation and business-rule errors with custom exceptions
- Use in-memory storage for quick testing and demonstration

## Project Structure

- core/ - shared exception definitions
- domain/books/ - book model, repository, and service logic
- domain/members/ - member model, repository, and service logic
- domain/loans/ - loan model, repository, and service logic
- cli.py - interactive console menu for the application

## Requirements

- Python 3.10 or newer
- No external libraries required

## How to Run

Run the application from the project root with:

```bash
python 02-intermediate/management-systems/library-management-system/cli.py
```

Once the program starts, you can use the menu to:

- add and search books
- add and manage members
- borrow and return books
- view loan details and overdue loans

## Example Usage

```python
from presentation.cli import LibraryManagementSystem

app = LibraryManagementSystem()
app.main_menu()
```

## Learning Goals

This project demonstrates:

- object-oriented programming
- separation of concerns
- exception handling
- service-layer design
- in-memory repository patterns
- interactive CLI development

## Notes

The current version uses in-memory storage, so all data is lost when the program exits.