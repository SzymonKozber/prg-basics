class Statistics:
    def __init__(self,numbers):
        self.numbers = numbers

    def add(self, number):
        self.numbers.append(number)

    def display(self):
        print(self.numbers)

    def max(self):
        print(max(self.numbers))

    def min(self):
        print(min(self.numbers))

    def mean(self):
        arithetic_mean = sum(self.numbers)/len(self.numbers)
        print(arithetic_mean)

    def median(self):
        sorted_nums = sorted(self.numbers)
        n = len(sorted_nums)
        mid = n // 2
        if n % 2 == 1:
            return sorted_nums[mid]
        else:
            return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2

    