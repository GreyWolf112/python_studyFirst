class Student:
    #类属性,所有方法中都有的属性,共享
    yuwen =99
    # __init__ 初始化方法,在创建对象的时候进行调用
    # self 类中定义方法的第一个参数,表示当前创建的实例对象
    def __init__(self, name: str, age: int, score: float):
        self.name = name
        self.age = age
        self.score = score
        # 获取当前字段的长度

    def __len__(self):
        return len(self.name)

    # 不使用魔法方法,返回的系统的内存值<__main__.Student object at 0x103e5c980>  ,使用内存值之后,会返回字符串,容器类型的需要使用repr
    def __str__(self):
        return f"{self.name} {self.age} {self.score}"

    # 容器list,set等等,调用当前魔法方法,如果是单个会优先调用str的魔法方法 ,如果没有在调用repr
    def __repr__(self):
        return f"{self.name} {self.age} {self.score}"

    # 在比较两个方法是否相等的时候调用当前方法
    def __eq__(self, value: object, /) -> bool:
        return value == self.score

    # 在比较方法大小的时候可以调用当前的方法,
    def __gt__(self, value, /) -> bool:
        return self.score > value.score


# 判断是否导入,未导入执行
if __name__ == "__main__":
    student_info = Student("zhangsan", 18, 100)
    # 以字典的形式进行输出
    # print(student_info.__dict__)
    # print(len(student_info))

    student_info1 = Student("wangwu", 18, 99.8)
    stu = [student_info, student_info1]
    # print(student_info)
    # print(stu)
print(student_info == student_info1)
print(student_info > student_info1)
