from datetime import datetime
class Book:
    def __init__(self, price, title):
        self.price=price
        self.title=title
        self.date = datetime.now().strftime("%Y-%m-%d")
        if self.price<0:
            raise ValueError("Price can't be negative")

class Library(Book):
    def __init__(self):
        self.books=[]
    def add_book(self,book):
        self.books.append(book)    
    def show_books(self):
        for b in self.books:
            print(f"Title: {b.title}, Price: {b.price}, Date Added: {b.date}")
lib=Library()
b1=Book(100,"Python Programming")
b2=Book(50,"Twisted")
lib.add_book(b1)
lib.add_book(b2)
lib.show_books()
