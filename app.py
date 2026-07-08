class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.reviews = []

    def add_review(self, review):
        self.reviews.append(review)

    def count(self):
        return len(self.reviews)

    def display(self):
        for review in self.reviews:
            print(review)


b1 = Book("The man", "Roshan")

b1.add_review("Bad")
b1.add_review("Good")
b1.add_review("Super")


print(b1.count())
print("-----Review------")
b1.display()

# Student 
Learning = "Git and Github"


        



     