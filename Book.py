class Book:

    def __init__(self,title,author):
        self.title=title
        self.author=author

    def summary(self):
        print("Book Title:", self.title)
        print("Book Author:", self.author)

b1=Book("The Alchemist", "Paulo Cohelo")
b1.summary()