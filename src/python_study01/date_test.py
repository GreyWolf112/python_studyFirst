"""
    案例:
    开发一个教务管理系统，在该系统中可以维护和管理学员的成绩信息，具体需求如下：
        1. 添加学生信息：根据提示录入学生姓名、语文、数学、英语成绩，录入完成保存到系统中。
        2. 修改学生信息：要求输入要修改的学生姓名，然后再提示输入语文、数学、英语成绩，输入完成后修改学员信息。
        3. 删除学生信息：要求输入要删除的学生姓名，根据姓名删除学生信息。
        4. 查询学生信息：要求输入要查询的学生姓名，根据姓名查询学生信息并输出。
        5. 列出所有学生：遍历所有学生信息并输出。
        6. 统计班级成绩：统计班级语文、数学、英语成绩的最高分、最低分、平均分，以及语文、数学、英语最高分和最低分的学员姓名。
        7. 退出系统。
"""

menu = """
# # # # # # # # # # # # # # # # # # # # # # # # # # 【菜单】 # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  1. 添加学生信息   2. 修改学生信息   3. 删除学生信息   4. 查询学生信息   5. 列出所有学生   6. 统计班级成绩   7. 退出系统       #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
"""
print("欢迎使用教务管理系统 ~")

student_scores = {}

while True:
    print(menu)
    student_caozuo = input("请输入您的操作(1-7)")
    match student_caozuo:
        # 添加学生
        case "1":
            name = input("请输入添加学生姓名")
            if name not in student_scores:
                chinese = int(input("请输入语文成绩"))
                math = int(input("请输入数学成绩"))
                english = int(input("请输入英语成绩"))
                student_scores[name] = {"chinese": chinese, "math": math, "english": english}
                print("添加成功~")
            else:
                print("学生已存在,清重新输入~")
                continue
        case "2":
            name = input("请输入需要修改的学生姓名~")
            if name in student_scores:
                chinese = int(input("请输入语文成绩"))
                math = int(input("请输入数学成绩"))
                english = int(input("请输入英语成绩"))
                student_scores[name] = {"chinese": chinese, "math": math, "english": english}
                print("修改成功~")
            else:
                print("学生不存在,请重新输入~")
                continue
        case "3":
            name = input("请输入需要删除的学生~")
            if name in student_scores:
                print(f"删除成功,删除的学生是:{student_scores.pop(name)}")
            else:
                print("学生不存在,请重新输入~")
                continue
        case "4":
            name = input("请输入需要查询的学生~")
            if name in student_scores:
                student_info = student_scores[name]
                print(f"学生是:{name},他的成绩是{student_info}")
            else:
                print("学生不存在,请重新输入~")
                continue
        case "5":
            for name_info in student_scores.keys():
                student_info = student_scores[name_info]
                print(f"学生是:{name_info},成绩是:{student_info}")
        case "6":
            chinese_score = []
            math_score = []
            english_score = []
            for score in student_scores.keys():
                student1 = student_scores[score]
                chinese_score.append(student1["chinese"])
                math_score.append(student1["math"])
                english_score.append(student1["english"])
            print(
                f"语文成绩最高分是:{max(chinese_score)},最低分是:{min(chinese_score)},平均分是:{sum(chinese_score) / len(chinese_score):.1f}")
            print(
                f"数学成绩最高分是:{max(math_score)},最低分是:{min(math_score)},平均分是:{sum(math_score) / len(math_score):.1f}")
            print(
                f"英语成绩最高分是:{max(english_score)},最低分是:{min(english_score)},平均分是:{sum(english_score) / len(english_score):.1f}")

            chinese_max = [name for name, score in student_scores.items() if score["chinese"] == max(chinese_score)]
            chinese_min = [name for name, score in student_scores.items() if score["chinese"] == min(chinese_score)]

            math_max = [name for name, score in student_scores.items() if score["math"] == max(math_score)]
            math_min = [name for name, score in student_scores.items() if score["math"] == min(math_score)]

            english_max = [name for name, score in student_scores.items() if score["english"] == max(english_score)]
            english_min = [name for name, score in student_scores.items() if score["english"] == min(english_score)]

            print(f"语文成绩最低的是:{chinese_min},最高的是:{chinese_max}")
            print(f"数学成绩最低的是:{math_min},最高的是:{math_max}")
            print(f"英语成绩最低的是:{english_min},最高的是:{english_max}")

        case "7":
            print("欢迎下次光临~")
            break
        case _:
            print("输入错误,重新输入~")
            continue
