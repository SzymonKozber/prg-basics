from ebook import Ebook


def main():
  # 1. Create a book
  book = Ebook("Dune", "Frank Herbert", 412)

  # 2. Open a book
  book.open()

  # 3. Display a book status
  book.show_status()

  # 4. Read a few pages
  book.next_page()
  book.next_page()
  book.next_page()

  # 5. Display a book status
  book.show_status()

  # 6. Close a book
  book.close()

  # 7. Read a few pages (book is closed)
  book.next_page()
  book.previous_page()


if __name__ == "__main__":
  main()
