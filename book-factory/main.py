import random


class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __repr__(self):
        return f"Book(title='{self.title}', author='{self.author}', year={self.year})"


def create_random_book():
    titles = [
        "The Lost World",
        "Shadow Rising",
        "Ocean of Stars",
        "Silent Forest",
        "Golden Empire",
    ]

    authors = [
        "Alice Smith",
        "John Carter",
        "Emma Wilson",
        "Michael Brown",
        "Sophia Taylor",
    ]

    title = random.choice(titles)
    author = random.choice(authors)
    year = random.randint(1900, 2025)

    return Book(title, author, year)


def main():
    b1 = create_random_book()
    print(b1)


if __name__ == "__main__":
    main()
