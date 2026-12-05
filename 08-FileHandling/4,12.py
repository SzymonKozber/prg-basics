import csv

def copy_genre(genre, output_filename):
    with open('books.csv', 'r', encoding='utf-8') as infile:
        reader = csv.reader(infile)
        next(reader)  # pomijamy nagłówek
        with open(output_filename, 'w', encoding='utf-8') as outfile:
            for row in reader:
                if row[2] == genre:
                    outfile.write(','.join(row) + '\n')

def main():
    copy_genre("Fantasy", "books_fantasy.txt")
    copy_genre("Historical", "books_historical.txt")
    copy_genre("Romance", "books_romance.txt")
    copy_genre("Classic", "books_classic.txt")

if __name__ == "__main__":
    main()