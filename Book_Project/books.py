from fastapi import Body, FastAPI

app = FastAPI()

BOOKS = [
    {'title': 'Title One', 'author': 'Author One', 'category': 'Science'},
    {'title': 'Title Two', 'author': 'Author Two', 'category': 'Science'},
    {'title': 'Title Three', 'author': 'Author Three', 'category': 'History'},
    {'title': 'Title Four', 'author': 'Author Four', 'category': 'Math'},
    {'title': 'Title Five', 'author': 'Author Five', 'category': 'Math'},
    {'title': 'Title Six', 'author': 'Author Two', 'category': 'Math'},
]

# GET - Read Data
@app.get("/books")
async def read_all_books():
    return BOOKS

# path parameter
@app.get("/books/{book_title}")
async def read_book(book_title: str):
    for book in BOOKS:
        if book['title'].casefold() == book_title.casefold():
            return book
    return {"error": "Book not found"}

# fetch books by Author (Path params)
@app.get("/books/author/{book_author}")
async def get_book_by_author(book_author: str):
    books_to_return = []
    for book in BOOKS:
        if book['author'].casefold() == book_author.casefold():
            books_to_return.append(book)
    return books_to_return

# query parameter /
@app.get("/books/")
async def read_books_by_category(category: str):
    books_to_return = []
    for book in BOOKS:
        if book['category'].casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return

#query + path parameter = {} + /
@app.get("/books/{book_author}/")
async def read_author_category_by_query(book_author:str, category: str):
    books_to_return = []
    for book in BOOKS:
        if book['author'].casefold() == book_author.casefold() and book['category'].casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return

# POST - Create
@app.post("/books/create_book")
async def create_book(new_book=Body()):
    BOOKS.append(new_book)
    return {"message": "Book is added successfully."}


# PUT - Update
@app.put("/books/update_book")
async def update_book(updated_book=Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i]['title'].casefold() == updated_book['title'].casefold():
            BOOKS[i] = updated_book
            return {"message": "Book is updated successfully."}


# DELETE
@app.delete("/books/delete_book")
async def delete_book(book_title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i]['title'].casefold() == book_title.casefold():
            BOOKS.pop(i)
            return {"message": "Book is deleted successfully."}