class C:
    def __init__(self, name, surname, age, seniority):
        self.name = name
        self.surname = surname
        self.age = age
        self.seniority = seniority

    def __str__(self):
        text = f"{self.surname}{self.name[0]}{self.seniority}"
        if self.age >= 18:
            return text.upper()
        else:
            return text.lower()

print(C("Anna", "May", 17,7))