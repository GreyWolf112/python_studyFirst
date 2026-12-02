# string = "hello_world。***    "
# # find   查找当前字符的索引位置,,如果找不到返回-1
# print(string.find("world"))
# # count  查询当前字符有多少个
# print(string.count("l"))
# # upper  将字符中的内容替换为大写
# print(string.upper())
# # lower 将字符中的内容替换为小写
# print(string.lower())
# # split 截取字符串,从哪里开始截取进行分开,可以拆分为多个字符串
# print(string.split("_"))
# # strip 去除两头空格 ,也可以指定去除两头特殊字符
# print(string.strip())
# s3 =string.strip("*")
# print(s3)
# # replace  指定内容进行替换
# print(string.replace("h","c"))
# # capitalize 将第一个字符变为大写
# s4 =string.capitalize()
# print(s4)


while True:
    email = input("please input your email")

    if email == "":
        print("邮箱不能为空,请重新输入")
        continue

    if email.find("@") != -1 and email.find(".") != -1:
        print(f"你的邮箱是:{email},输入正确")
        break
    else:
        print("格式不正确,请重新输入")
