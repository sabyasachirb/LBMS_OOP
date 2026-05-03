# Library Management System

A Python project that demonstrates the four core principles of Object-Oriented Programming (OOP) through a simple library management system.

---

## OOP Concepts Covered

| Principle | Where It's Used |
|---|---|
| **Abstraction** | `LibraryItem` is an abstract base class (ABC) with an abstract method `get_info()` |
| **Encapsulation** | All attributes are private (`_name`) and exposed via `@property` decorators |
| **Inheritance** | `Book` and `Magazine` inherit from `LibraryItem` |
| **Polymorphism** | `get_info()` behaves differently for `Book` vs `Magazine` |

---

## Project Structure

```
library_system.py
│
├── LibraryItem (Abstract Base Class)
│   ├── Book
│   └── Magazine
│
├── Member
└── Library
```

### Classes

- **`LibraryItem`** — Abstract base class. Defines shared attributes (`title`, `author`, `item_id`) and enforces the `get_info()` contract on subclasses.
- **`Book`** — Inherits from `LibraryItem`. Adds `genre` and `pages`.
- **`Magazine`** — Inherits from `LibraryItem`. Adds `issue_number` and `category`.
- **`Member`** — Represents a library member. Tracks borrowed items and handles borrow/return logic.
- **`Library`** — The main orchestrator. Manages the catalog and registered members, and supports search.

---

## Requirements

- Python 3.10 or higher
- No third-party libraries needed — uses only the standard library (`abc`, `datetime`)

---

## How to Run

**1. Check your Python version**

```bash
python --version
```

**2. Clone or download the file**

```bash
git clone https://github.com/your-username/library-management-system.git
cd library-management-system
```

Or simply download `library_system.py` directly.

**3. Run the script**

```bash
python library_system.py
```

On Mac/Linux:

```bash
python3 library_system.py
```

---

## Sample Output

```
──────────────────────────────────────────────────
  Setting up the library
──────────────────────────────────────────────────
  Added to catalog: 'The Pragmatic Programmer' [B001]
  Added to catalog: 'Clean Code' [B002]
  Added to catalog: 'Dune' [B003]
  Registered member: Alice [M1000]
  Registered member: Bob [M1001]

  ── City Public Library Catalog ──
  [  ]  The Pragmatic Programmer — David Thomas
  [  ]  Clean Code — Robert Martin
  [  ]  Dune — Frank Herbert

  Catalog: 5 items | Checked out: 0 | Available: 5
```

---

## Key Features

- Add books and magazines to the library catalog
- Register members and track their borrowed items
- Checkout and return items with status validation
- Search catalog by title or author (case-insensitive)
- View live catalog stats (total, checked out, available)
- Encapsulation guards prevent invalid operations (e.g. checking out an already-borrowed item raises a `ValueError`)

---

## Extending the Project

Some ideas to build on top of this:

- Add a `DVD` or `AudioBook` class — just inherit from `LibraryItem` and implement `get_info()`
- Add due dates and overdue fine calculation to `LibraryItem`
- Persist the catalog to a JSON file using the `json` module
- Build a CLI menu using `input()` for interactive use
- Add a `Librarian` class with admin-only methods like `remove_item()`

---

## License

This project is open source and free to use for learning purposes.
