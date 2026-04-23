
import json, os
from datetime import datetime, timedelta

BOOKS_FILE = "books.json"
MEMBERS_FILE = "members.json"
BORROW_FILE = "borrows.json"

def load(f): return json.load(open(f)) if os.path.exists(f) else {}
def save(f, d): json.dump(d, open(f,"w"), indent=2)

def add_book(books):
    isbn = input("ISBN: ")
    books[isbn] = {"title": input("Title: "), "author": input("Author: "),
                   "copies": int(input("Copies: ")), "available": int(input("Available copies: "))}
    save(BOOKS_FILE, books)
    print("Book added!")

def search_book(books):
    q = input("Search by title or author: ").lower()
    found = [(k,v) for k,v in books.items() if q in v["title"].lower() or q in v["author"].lower()]
    if not found:
        print("No books found.")
        return
    print(f"\n{'ISBN':<15} {'Title':<30} {'Author':<20} {'Available'}")
    print("-" * 75)
    for isbn, b in found:
        print(f"{isbn:<15} {b['title']:<30} {b['author']:<20} {b['available']}/{b['copies']}")

def add_member(members):
    mid = input("Member ID: ")
    members[mid] = {"name": input("Name: "), "email": input("Email: "), "joined": str(datetime.now().date())}
    save(MEMBERS_FILE, members)
    print("Member registered!")

def issue_book(books, members, borrows):
    isbn = input("ISBN: ")
    mid = input("Member ID: ")
    if isbn not in books: print("Book not found."); return
    if mid not in members: print("Member not found."); return
    if books[isbn]["available"] < 1: print("No copies available."); return
    key = f"{isbn}-{mid}-{datetime.now().strftime('%Y%m%d%H%M%S')}"
    borrows[key] = {"isbn": isbn, "member": mid, "issued": str(datetime.now().date()),
                    "due": str((datetime.now() + timedelta(days=14)).date()), "returned": False}
    books[isbn]["available"] -= 1
    save(BOOKS_FILE, books); save(BORROW_FILE, borrows)
    print(f"Book issued! Due: {borrows[key]['due']}")

def return_book(books, borrows):
    isbn = input("ISBN: "); mid = input("Member ID: ")
    for k, b in borrows.items():
        if b["isbn"] == isbn and b["member"] == mid and not b["returned"]:
            b["returned"] = True
            books[isbn]["available"] += 1
            save(BOOKS_FILE, books); save(BORROW_FILE, borrows)
            print("Book returned successfully!"); return
    print("No active borrow record found.")

def main():
    books = load(BOOKS_FILE); members = load(MEMBERS_FILE); borrows = load(BORROW_FILE)
    while True:
        print("\n=== Library System ===")
        print("1.Add Book  2.Search  3.Add Member  4.Issue  5.Return  6.Exit")
        ch = input("Choose: ")
        if ch=="1": add_book(books)
        elif ch=="2": search_book(books)
        elif ch=="3": add_member(members)
        elif ch=="4": issue_book(books, members, borrows)
        elif ch=="5": return_book(books, borrows)
        elif ch=="6": break

if __name__ == "__main__":
    main()
