class Drive:
    def __init__(self, name, price, model, year):
        self.name = name
        self.price = price
        self.model = model
        self.year = year

    def car(self):
         print(f"{self.name}驾驶着 {self.price} {self.model} {self.year}")


class AuDiAi:
    def __init__(self, ai__version="1.0"):
        self.ai__version = ai__version

    def car(self):
         print(f"ai版本号是:{self.ai__version}")

    def start(self):
         print(f"开始行走")

# 继承Drive,AuDiAi两个类
class AudiCar(Drive, AuDiAi):
    # 重写初始化这个方法,当父类不满足的时候需要重写
    def __init__(self, name, price, model, year, ai__version="1.0"):
        Drive.__init__(self, name, price, model, year)
        AuDiAi.__init__(self, ai__version)

    def car(self):
        Drive.car(self)
        AuDiAi.car(self)


if __name__ == "__main__":
        # 需要找一个对象接受创建的类
        a1 = AudiCar("奥迪", 8000000, "Rs8", 2027, "1.1")
        a1.start()
        a1.car()
