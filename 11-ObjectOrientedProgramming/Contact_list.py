class Contact_list:
    def __init__(self):
        self.store = []

    def add(self, contact):
        self.store.append(contact)

    def display(self):
        for contact in self.store:
            print(contact)
