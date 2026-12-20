# Name: Vinnet Kumar Vaishnav
# ERP ID: RU-25-11604
# Unit: 3
# Question: 3.3

from datetime import date

class Book:
    def __init__(self, isbn, title, author):
        if not Book.valid_isbn(isbn):
            raise ValueError("ISBN must contain 10 or 13 digits.")
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed = {}
        self.fine_balance = 0.0

class Library:
    default_loan_days = 14

    def __init__(self):
        self.catalog, self.members, self.logs = {}, {}, []

    @classmethod
    def set_loan_days(cls, days):
        if days <= 0: raise ValueError("Loan days must be positive.")
        cls.default_loan_days = days

    def add_book(self, book):
        self.catalog[book.isbn] = book

    def add_member(self, member):
        self.members[member.member_id] = member

    def search(self, keyword):
        key = keyword.lower()
        return [b for b in self.catalog.values()
                if key in b.title.lower() or key in b.author.lower()]

    def issue(self, member_id, isbn):
        member, book = self.members[member_id], self.catalog[isbn]
        if not book.available: raise ValueError("Book is not available.")
        if len(member.borrowed) >= 3: raise ValueError("Borrowing limit (3) reached.")
        book.available = False
        member.borrowed[isbn] = date.today()
        self.logs.append(f"ISSUED {isbn} to {member_id} on {date.today()}")

    def return_book(self, member_id, isbn, days_kept):
        member, book = self.members[member_id], self.catalog[isbn]
        if isbn not in member.borrowed: raise ValueError("This member has not borrowed the book.")
        late_days = max(0, days_kept - self.default_loan_days)
        fine = late_days * 2
        member.fine_balance += fine
        del member.borrowed[isbn]
        book.available = True
        self.logs.append(f"RETURNED {isbn} by {member_id}; fine Rs. {fine:.2f}")
        return fine

def main():
    library = Library()
    for book in [
        Book("1234567890", "Python Basics", "A. Sharma"),
        Book("1234567891", "Data Science", "R. Verma"),
        Book("1234567892", "Clean Code", "R. Martin")
    ]:
        library.add_book(book)
    library.add_member(Member("M01", "Vinnet"))
    print("Library Management Demo")
    while True:
        print("\n1 Search  2 Issue  3 Return  4 Show books  5 Transaction log  0 Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "0": break
            elif choice == "1":
                for book in library.search(input("Title/author keyword: ")):
                    print(book.isbn, book.title, "-", book.author, "| Available:", book.available)
            elif choice == "2":
                library.issue(input("Member ID: "), input("ISBN: "))
                print("Book issued successfully.")
            elif choice == "3":
                member_id, isbn = input("Member ID: "), input("ISBN: ")
                days = int(input("Number of days kept: "))
                print("Fine: Rs.", library.return_book(member_id, isbn, days))
            elif choice == "4":
                for book in library.catalog.values():
                    print(book.isbn, book.title, "| Available:", book.available)
            elif choice == "5":
                print("\n".join(library.logs) if library.logs else "No transactions yet.")
            else:
                print("Invalid choice.")
        except (KeyError, ValueError) as error:
            print("Unable to complete request:", error)

if __name__ == "__main__":
    main()
