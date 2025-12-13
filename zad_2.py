class Student:
    def __init__(self, first_name, last_name, student_id):
        self.first_name = first_name
        self.last_name = last_name
        self.student_id = student_id

    def __str__(self):
        return f"Student: {self.first_name}, {self.last_name}"


class Library:
    def __init__(self, city, street, zip_code, open_hours, phone):
        self.city = city
        self.street = street
        self.zip_code = zip_code
        self.open_hours = open_hours
        self.phone = phone

    def __str__(self):
        return f"Library in {self.city}, {self.street}"


class Employee:
    def __init__(
        self,
        first_name,
        last_name,
        hire_date,
        birth_date,
        city,
        street,
        zip_code,
        phone,
    ):
        self.first_name = first_name
        self.last_name = last_name
        self.hire_date = hire_date
        self.birth_date = birth_date
        self.city = city
        self.street = street
        self.zip_code = zip_code
        self.phone = phone

    def __str__(self):
        return f"Employee: {self.first_name}, {self.last_name}"


class Book:
    def __init__(
        self,
        library: Library,
        publication_date,
        author_name,
        author_surname,
        number_of_pages,
    ):
        self.library = library
        self.publication_date = publication_date
        self.author_name = author_name
        self.author_surname = author_surname
        self.number_of_pages = number_of_pages

    def __str__(self):
        return f"Book by {self.author_name}, {self.author_surname}"


class Order:
    def __init__(
        self, employee: Employee, student: Student, books: list[Book], order_date: str
    ):
        self.employee = employee
        self.student = student
        self.books = books
        self.order_date = order_date

    def __str__(self):
        return f"Order: {self.employee}, {self.student}, {len(self.books)}"


library1 = Library("Katowice", "Plebiscytowa 14", "40-630", "8-24", "508325856")
library2 = Library("Warszawa", "Marszałkowska 15", "00-002", "8-18", "692222245")

employee1 = Employee(
    "Magdalena",
    "Wąs",
    "2025-10-15",
    "1990-03-16",
    "Wrocław",
    "Długa",
    "30-543",
    "504904877",
)
employee2 = Employee(
    "Wojciech",
    "Mann",
    "2024-09-09",
    "1965-10-10",
    "Elbląg",
    "Poprzeczna 3",
    "20-034",
    "537972000",
)
employee3 = Employee(
    "Aleksandra",
    "Dzik",
    "2019-05-01",
    "1991-10-11",
    "Katowice",
    "Brynowska 16",
    "40-635",
    "888904765",
)

student1 = Student("Katarzyna", "Wilk", "S8172465")
student2 = Student("Witkor", "Marny", "S8394851")
student3 = Student("Alicja", "Płot", "S0004959")

book1 = Book(library1, "2001", "Adam", "Biejat", 300)
book2 = Book(library2, "2002", "Bolesław", "Prus", 400)
book3 = Book(library1, "1990", "Juliusz", "Słowacki", 200)
book4 = Book(library2, "1988", "Rafał", "Wojaczek", 150)
book5 = Book(library1, "1970", "Halina", "Poświatowska", 190)

order1 = Order(employee1, student1, [book1, book2], "2025-11-25")
order2 = Order(employee2, student2, [book3, book4, book5], "2025-12-12")

print(order1)
print(order2)
