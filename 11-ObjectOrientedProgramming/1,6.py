class Phone:
    def __init__(self, is_on=False, volume=0, battery=100):
        self.is_on = is_on
        self.volume = volume
        self.battery = battery

    def wake(self):
        self.is_on = True

    def close(self):
        self.is_on = False

    def louder(self, amount=1):
        self.volume += amount


def main():
    my_phone = Phone(is_on=False, volume=12, battery=85)
    
    # Wywołanie metod
    my_phone.wake()
    my_phone.louder(10)

    # Wyświetlenie właściwości obiektu
    print(f"Is on: {my_phone.is_on}")
    print(f"Volume: {my_phone.volume}")
    print(f"Battery: {my_phone.battery}%")


if __name__ == "__main__":
    main()
