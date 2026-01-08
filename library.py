class Library:
    def __init__(self):
        self.books=[]
        self.no_books=0
        
    def add_book(self, book):
        if (book in self.books):
            print(f"{book} is already in the library.")
        else:
            self.books.append(book)
            self.no_books=len(self.books)
            print(f"{book} is added to the library.")
        
    def remove_book(self, book):
        if (self.no_books==0):
            print("Library has no books!")
            
        elif (book not in self.books):
            print(f"{book} is not in the Library.")
            
        else:
            self.books.remove(book)
            self.no_books=len(self.books)
            print(f"{book} is removed from the library.")
         
    def search_book(self, book):
        if (self.no_books==0):
            print("Library has no books.")
        elif (book not in self.books):
            print(f"{book} is not in the Library.")
        else:
            shelve=self.books.index(book) + 1
            print(f"{book} is on shelve {shelve}") 
            
    def save_books(self):
        if self.no_books != 0:
            with open('Library_Books.txt', 'w') as lb:
                for book in self.books:
                    lb.write(book+ "\n")
            print("Books are saved successfully.")
        else: 
            print("No books are there to be saved.")    
         
    def show_info(self):
        if (self.no_books==0):
            print("Library has no books!")
        else:
            print(f"The library has {self.no_books} books and the books are: ")
            for books in self.books:
                print(books)
    
    def load_books(self):
        try:
            with open ('Library_Books.txt', 'r') as f:
                for line in f.readlines():
                    self.books.append(line.strip())
            self.no_books = len(self.books)
            print("Books have been loaded successfully.")

        except FileNotFoundError:
            print("No saved library found")
                
            
l1=Library()
l1.load_books()
while (True):
    print("\n----- LIBRARY MENU -----")
    print("1. Add Book")
    print("2. Remove Book")
    print("3. Search Book")
    print("4. Show Books")
    print("5. Save Books")
    print("6. Exit")
    
    try:
        choice = int(input("Enter Your choice: "))
        
    except ValueError:
        print("Only integer value is allowed!!")
        continue
        
    if(choice==1): 
        book=input("Enter book name: ")
        l1.add_book(book)
       
        
        
    elif(choice==2): 
        book=input("Enter book name: ")
        l1.remove_book(book)
        
        
        
    elif(choice==3): 
        book=input("Enter book name: ")
        l1.search_book(book)
        
        
        
    elif(choice==4): 
        l1.show_info()
        
    elif(choice==5):
        l1.save_books()
        
    elif(choice==6):
        print("Exiting from the Library")
        break
        
    else:
        print("Enter Valid Choice!!")
        


        