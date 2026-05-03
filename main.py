"""
Library Management System
Demonstrates: Encapsulation, Inheritance, Polymorphism, Abstraction
"""

from abc import ABC, abstractmethod
from datetime import datetime


# ── Abstraction ────────────────────────────────────────────────────────────────
class LibraryItem(ABC):
    """Abstract base class for all library items."""

    def __init__(self, title: str, author: str, item_id: str):
        # ── Encapsulation: private attributes exposed via properties ──
        self._title = title
        self._author = author
        self._item_id = item_id
        self._is_checked_out = False
        self._checkout_date = None

    @property
    def title(self):
        return self._title

    @property
    def author(self):
        return self._author

    @property
    def item_id(self):
        return self._item_id

    @property
    def is_checked_out(self):
        return self._is_checked_out

    # Abstract method — every subclass MUST implement this
    @abstractmethod
    def get_info(self) -> str:
        pass

    def checkout(self):
        if self._is_checked_out:
            raise ValueError(f"'{self._title}' is already checked out.")
        self._is_checked_out = True
        self._checkout_date = datetime.now()
        print(f"  Checked out: '{self._title}'")

    def return_item(self):
        if not self._is_checked_out:
            raise ValueError(f"'{self._title}' was not checked out.")
        self._is_checked_out = False
        self._checkout_date = None
        print(f"  Returned: '{self._title}'")

    def __repr__(self):
        status = "out" if self._is_checked_out else "available"
        return f"[{self.__class__.__name__}] {self._title} ({status})"


# ── Inheritance + Polymorphism ─────────────────────────────────────────────────
class Book(LibraryItem):
    """A book — inherits from LibraryItem."""

    def __init__(self, title: str, author: str, item_id: str,
                 genre: str, pages: int):
        super().__init__(title, author, item_id)
        self._genre = genre
        self._pages = pages

    @property
    def genre(self):
        return self._genre

    # Polymorphism: unique implementation of get_info()
    def get_info(self) -> str:
        status = "Checked out" if self._is_checked_out else "Available"
        return (
            f"  Book        : {self._title}\n"
            f"  Author      : {self._author}\n"
            f"  Genre       : {self._genre}\n"
            f"  Pages       : {self._pages}\n"
            f"  Item ID     : {self._item_id}\n"
            f"  Status      : {status}"
        )


class Magazine(LibraryItem):
    """A magazine — inherits from LibraryItem."""

    def __init__(self, title: str, author: str, item_id: str,
                 issue_number: int, category: str):
        super().__init__(title, author, item_id)
        self._issue_number = issue_number
        self._category = category

    @property
    def issue_number(self):
        return self._issue_number

    # Polymorphism: unique implementation of get_info()
    def get_info(self) -> str:
        status = "Checked out" if self._is_checked_out else "Available"
        return (
            f"  Magazine    : {self._title}\n"
            f"  Publisher   : {self._author}\n"
            f"  Issue #     : {self._issue_number}\n"
            f"  Category    : {self._category}\n"
            f"  Item ID     : {self._item_id}\n"
            f"  Status      : {status}"
        )


# ── Encapsulation in a standalone class ───────────────────────────────────────
class Member:
    """Represents a library member."""

    _next_id = 1000  # class-level counter

    def __init__(self, name: str):
        self._name = name
        self._member_id = f"M{Member._next_id}"
        Member._next_id += 1
        self._borrowed: list[LibraryItem] = []

    @property
    def name(self):
        return self._name

    @property
    def member_id(self):
        return self._member_id

    @property
    def borrowed_items(self):
        return list(self._borrowed)  # return a copy — encapsulation

    def borrow(self, item: LibraryItem):
        item.checkout()
        self._borrowed.append(item)
        print(f"  {self._name} borrowed '{item.title}'.")

    def return_item(self, item: LibraryItem):
        if item not in self._borrowed:
            raise ValueError(f"  {self._name} did not borrow '{item.title}'.")
        item.return_item()
        self._borrowed.remove(item)
        print(f"  {self._name} returned '{item.title}'.")

    def show_borrowed(self):
        if not self._borrowed:
            print(f"  {self._name} has no items borrowed.")
        else:
            print(f"  {self._name}'s borrowed items:")
            for item in self._borrowed:
                print(f"    - {item.title} ({item.__class__.__name__})")

    def __repr__(self):
        return f"Member({self._name}, id={self._member_id})"


# ── Library — orchestrates everything ─────────────────────────────────────────
class Library:
    """Manages the catalog and members."""

    def __init__(self, name: str):
        self._name = name
        self._catalog: dict[str, LibraryItem] = {}
        self._members: dict[str, Member] = {}

    def add_item(self, item: LibraryItem):
        self._catalog[item.item_id] = item
        print(f"  Added to catalog: '{item.title}' [{item.item_id}]")

    def register_member(self, member: Member):
        self._members[member.member_id] = member
        print(f"  Registered member: {member.name} [{member.member_id}]")

    def search(self, keyword: str) -> list[LibraryItem]:
        """Case-insensitive search across title and author."""
        kw = keyword.lower()
        return [
            item for item in self._catalog.values()
            if kw in item.title.lower() or kw in item.author.lower()
        ]

    def show_catalog(self):
        print(f"\n  ── {self._name} Catalog ──")
        if not self._catalog:
            print("  (empty)")
        for item in self._catalog.values():
            print(f"  {'[OUT]' if item.is_checked_out else '[  ] '} {item.title} — {item.author}")

    def stats(self):
        total = len(self._catalog)
        out = sum(1 for i in self._catalog.values() if i.is_checked_out)
        print(f"\n  Catalog: {total} items | Checked out: {out} | Available: {total - out}")
        print(f"  Members registered: {len(self._members)}")


# ── Demo ───────────────────────────────────────────────────────────────────────
def main():
    sep = "\n" + "─" * 50

    print(sep)
    print("  Setting up the library")
    print("─" * 50)

    lib = Library("City Public Library")

    # Add items
    b1 = Book("The Pragmatic Programmer", "David Thomas",  "B001", "Tech",   352)
    b2 = Book("Clean Code",               "Robert Martin", "B002", "Tech",   431)
    b3 = Book("Dune",                     "Frank Herbert", "B003", "Sci-Fi", 688)
    m1 = Magazine("National Geographic",  "Nat Geo",       "M001", 215, "Science")
    m2 = Magazine("Wired",               "Condé Nast",    "M002", 312, "Technology")

    for item in (b1, b2, b3, m1, m2):
        lib.add_item(item)

    # Register members
    alice = Member("Alice")
    bob   = Member("Bob")
    lib.register_member(alice)
    lib.register_member(bob)

    # Show initial catalog
    lib.show_catalog()
    lib.stats()

    print(sep)
    print("  Polymorphism — get_info() on different types")
    print("─" * 50)
    for item in (b1, m1):
        print(item.get_info())
        print()

    print(sep)
    print("  Members borrow items")
    print("─" * 50)
    alice.borrow(b1)
    alice.borrow(m1)
    bob.borrow(b3)

    alice.show_borrowed()
    bob.show_borrowed()
    lib.show_catalog()
    lib.stats()

    print(sep)
    print("  Search demo")
    print("─" * 50)
    results = lib.search("clean")
    print(f"  Search 'clean' → {len(results)} result(s):")
    for r in results:
        print(f"    {r}")

    results = lib.search("nat geo")
    print(f"  Search 'nat geo' → {len(results)} result(s):")
    for r in results:
        print(f"    {r}")

    print(sep)
    print("  Alice returns a book")
    print("─" * 50)
    alice.return_item(b1)
    alice.show_borrowed()
    lib.show_catalog()
    lib.stats()

    print(sep)
    print("  Encapsulation guard — double checkout raises an error")
    print("─" * 50)
    try:
        bob.borrow(b3)   # b3 is already checked out by Bob
    except ValueError as e:
        print(f"  Caught ValueError: {e}")


if __name__ == "__main__":
    main()