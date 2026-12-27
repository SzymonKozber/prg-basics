class Ebook:

  def __init__(self, title, author, number_of_pages):
    self.title = title
    self.author = author
    self.number_of_pages = number_of_pages
    self.current_page = 1
    self.is_open = False

  def open(self):
    self.is_open = True

  def close(self):
    self.is_open = False

  def show_status(self):
    if self.is_open:
      print(
          f"Title: {self.title}, Author: {self.author}, Pages:"
          f" {self.number_of_pages}, Current page: {self.current_page}"
      )
    else:
      print("The e-book is closed.")

  def next_page(self):
    if self.is_open:
      if self.current_page < self.number_of_pages:
        self.current_page += 1
      else:
        print("You are already on the last page.")
    else:
      print("The book is closed. Cannot go to the next page.")

  def previous_page(self):
    if self.is_open:
      if self.current_page > 1:
        self.current_page -= 1
      else:
        print("You are already on the first page.")
    else:
      print("The book is closed. Cannot go to the previous page.")
