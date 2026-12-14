# 学生管理系统

class StudentInfo:
    # 初始化学生信息
    def __init__(self, name, chinese, math, english):
        self.name = name
        self.chinese = chinese
        self.math = math
        self.english = english
        # 按照格式返回

    def __repr__(self) -> str:
        return f" 学生是:{self.name} | 语文成绩是:{self.chinese},数学成绩是:{self.math},英语成绩是:{self.english},总分:{self.chinese + self.math + self.english}"


# 教务管理系统
class ManagerStudent:
    def __init__(self):
        # 按照字典的形式进行返回,初始化时,空字典,按照一个一个添加进来的学生信息进行展示
        self.student_info = {}

    # 添加学生信息
    def addStu(self):
        name = input("请输入需要添加的学生~")
        if name not in self.student_info:
            chinese = int(input("请输入语文成绩"))
            math = int(input("请输入数学成绩"))
            english = int(input("请输入英语成绩"))
            if chinese >= 0 and math >= 0 and english >= 0:
                # 需要将学生信息存入到学生系统中
                s = StudentInfo(name, chinese, math, english)
                self.student_info[name] = s
                print("添加成功~")
            else:
                print("输入有误,请输入0-100之间的数字")

        else:
            print("输入有误,请重新输入")
            return

    # 修改学生信息
    def updateStu(self):
        name = input("请输入需要修改的学生~")
        if name in self.student_info:
            # 获取查询到的学生信息
            stu = self.student_info[name]
            print(f"获取到的学生信息是{stu}")

            chinese = int(input("请输入语文成绩"))
            math = int(input("请输入数学成绩"))
            english = int(input("请输入英语成绩"))

            if chinese >= 0 and math >= 0 and english >= 0:
                # 将输入的值赋值到字典中
                stu.chinese = chinese
                stu.math = math
                stu.english = english
                s = StudentInfo(name, chinese, math, english)
                self.student_info[name] = s
                print("修改成功~")
            else:
                print("输入有误,请输入0-100之间的数字")
        else:
            print("输入有误~,请重新输入")
            return

    # 删除学生信息
    def delStu(self):
        name = input("请输入删除的学生信息~")
        if name in self.student_info:
            # 根据字典中的key进行删除学生
            del self.student_info[name]
            print("删除成功~")
        else:
            print("输入有误~,请重新输入")
            return

    # 查询指定学生信息
    def queryStu(self):
        name = input("请输入查询的学生信息~")
        if name in self.student_info:
            stu: StudentInfo = self.student_info[name]
            print(stu)
        else:
            print("输入有误~,请重新输入")
            return

    # 查询所有学生的成绩
    def score(self):
        # 遍历字典拿到字典中所有的值
        for s in self.student_info.keys():
            print(self.student_info[s])

    def runStu(self):
        print("欢迎光临学生管理系统~")

        while True:

            print("1.添加学生,2.修改学生成绩,3.删除学生,4查询指定学生,5.查询所有学生的成绩,6.退出系统")
            num = int(input(" 请输入1-6之间的数字~"))
            match num:
                case 1:
                    self.addStu()
                case 2:
                    self.updateStu()
                case 3:
                    self.delStu()
                case 4:
                    self.queryStu()
                case 5:
                    self.score()
                case 6:
                    print("再见")
                    break
                case _:
                    print("输入有误请重新输入~")


if __name__ == "__main__":
    manager = ManagerStudent()
    manager.runStu()
