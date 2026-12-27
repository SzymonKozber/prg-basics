from Contact_list import Contact_list
from kontakt import Contact


def main():
    contacts = Contact_list()
    contacts.add(Contact("John Brown", "brown@onet.pl", 555234000))
    contacts.add(Contact("Anna May", "am@o2.pl", 232000199))
    contacts.add(Contact("George Small", "smallg@google.pl", 222999100))
    contacts.add(Contact("Paola Big", "bigpaola@poczta.pl", 100200300))
    contacts.display()


if __name__ == "__main__":
    main()
