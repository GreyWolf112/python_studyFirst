#多态写法,鸭子写法,多态是指同一方法,具有不同的表现形态
#关注对象的行为,不是对象的类型
class People:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def jump(self):
        print(f"{self.name},{self.age} 人跳了")

class Dog:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def jump(self):
        print(f"{self.name},{self.age} 狗跳了")


class Duck:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def jump(self):
        print(f"{self.name},{self.age} 鸭子跳了")

#当前不需要传入类型,在调用的时候在传入所需要的类型,如果传入某一个类型会导致传递不了其他的类方法
def jump(j):
    j.jump()

if __name__ == '__main__':
    #传入哪个对象调用哪个
    jump(Dog("hashiqi",20))
    jump(People("张三",334))

