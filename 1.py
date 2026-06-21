class Book:
    def __init__(self, title ,author):
        self.title = title 
        self.author = author 
        self.is_borrowed = False 
    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True 
            print("Confirmation : ", self.title , "has been borrowed")
        else:
            print("Notice: ", self.title ,"is already borrowed")
    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False 
            print("confirmation: ", self.title , "has been returned")
        else: 
            print("Notice: ", self.title ,"has not been returned" )
book1 = Book("big book1", "cool author1")
book2 = Book("big book2", "cool author2")
book3 = Book("big book3", "cool author3")


book1.borrow() 
book2.borrow()
book3.borrow()

book1.return_book()
book2.borrow()
book3.borrow()