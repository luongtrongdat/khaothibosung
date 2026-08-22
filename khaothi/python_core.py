books = [ 
    {"code": "B301", "title": "Python Basic", "price": 150000, "status": "available"}, 
    {"code": " b101 ", "title": "Java Core", "price": 200000, "status": "available"}, 
    {"code": "B202", "title": "FastAPI Web", "price": 350000, "status": "borrowed"}, 
    {"code": "B102", "title": "MySQL Database", "price": 180000, "status": "available"}, 
    {"code": "B302", "title": "ReactJS", "price": 300000, "status": "borrowed"} 
]

def normalize_books(books):
    normalize_books = []
    for book in books:
        code = book["code"].strip().upper()
        title = book["title"].strip().upper()
        price = book["price"]
        status = book["status"].strip().lower()
        if code.startswith("B") and code[1:].isdigit():
            normalize_books.append({
                "code": code,
                "title": title,
                "price": price,
                "status": status
            })
    return normalize_books

def find_books_by_price(books, max_price, status=None):
    result = []
    for book in books:
        if book["price"] <= max_price:
            if status is None or book["status"] == status:
                result.append(book)
    return result

def bubble_sort_books_by_price(books):
    n = len(books)
    for i in range(n):
        swapped = False
        for j in range(0, n-i-1):
            if books[j]["price"] < books[j+1]["price"]:
                books[j], books[j+1] = books[j+1], books[j]
                swapped = True
        if not swapped:
            break
    return books