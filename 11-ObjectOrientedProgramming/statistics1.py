from stats import Statistics
def main():
    num = Statistics([12,37,6,9,17])
    num.add(14)
    num.display()
    num.max()
    num.min()
    num.mean()
    print(num.median())


if __name__ == "__main__":
    main()