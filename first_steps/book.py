class Book:
    def __init__(self,name:str,author:str,pages:int) -> None:
        if pages <= 0:
            raise ValueError('Pages must be positive')

        self.name = name
        self.author = author
        self.pages = pages

    def __str__(self) -> str:
        return(f'Book name: {self.name}\n'
            f'Book author: {self.author}\n'
            f'Book pages: {self.pages}')

    def is_long_book(self) -> bool:
        return self.pages > 300

    def change_author(self,new_author:str) -> str:
        self.author = new_author


    def add_pages(self,new_pages:int) -> None:
        if new_pages <= 0:
            raise ValueError('Ne pages must be positive')
        self.pages += new_pages

    def get_reading_time(self,pages_per_hour: int) -> float:
        if pages_per_hour < 0:
            raise ValueError('Reading speed must be positive')

        return self.pages / pages_per_hour



book = Book('My Book', 'Me', 200)

# print(book)
print(book.is_long_book())
print(book.change_author('Drago'))
book.add_pages(20)

print(book)
print(book.get_reading_time(5))