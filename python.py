class Car:
    def __init__(self, Марка, Год, Цвет):
        self.Марка = Марка
        self.Год = Год
        self.Цвет = Цвет

    def info(self):
        print(f"Марка : {self.Марка}, Год : {self.Год}, Цвет : {self.Цвет}")

car = Car("Toyta", 2020, "Белый")
car.info()


class Phone:
    def __init__(self, model, battery):
        self.model = model
        self.battery = battery

    def charge(self):
        self.battery = 100
        print(f"Заряд: {self.battery}%")

    def use(self):
        if self.battery >= 10:
            self.battery -= 10
        else:
            self.battery = 0
        print(f"Заряд: {self.battery}%")

my_phone = Phone("iPhone 13", 70)

print("Телефон используется")
my_phone.use()