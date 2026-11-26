# # i =1
# total = 0
# he = 0
# for i in range(1, 100):
#     if i % 2 == 1:
#         total += i
#     i += 1
# print(total)
#
# for s in range(100, 501):
#     if s % 3 == 0:
#         he+=s
# print(he)
#
# for kuangdu in range(1,10):
#     for changdu in range(1,kuangdu+1):
#         print(f"{kuangdu}*{changdu} = {kuangdu * changdu}", end=" \t ")
# # 换行效果
#     print()
from random import random

# for i in range(1, 8):
#     for j in range(1, i + 1):
#         if i <= 4:
#             print("*", end="")
#
#     print()

# l =int(input("qingshuru"))
# s =int(input("qingshuru"))
#
# for i in range(l):
#     for j in range(s):
#         print("* ",end="")
#
#     print()


# for user in user_id:
#     for passwd in pass_world:
#         if (user == user_id1 and passwd == passwd1) or (user == user_id2 and passwd == passwd2) or (user_id3 == user and passwd ==passwd3) and (user != "" and passwd != ""):
#             print("登录成功")
#         else:
#             user_id = input("请输入用户名")
#             pass_world = input("请输入密码")


# while True:
#     user_id1 = "123";
#     user_id2 = "1234";
#     user_id3 = "12345";
#     passwd1 = "123";
#     passwd2 = "1234";
#     passwd3 = "12345";
#
#     user_id = input("请输入用户名")
#     pass_world = input("请输入密码")
#     if user_id != "" or pass_world != "":
#         if (user_id == user_id1 and pass_world == passwd1) or (user_id == user_id2 and pass_world == passwd2) or (
#                 user_id3 == user_id and pass_world == passwd3):
#             print("登录成功")
#             break;
#         else:
#             print("请重新输入")
#     else:
#         print("帐号和密码不能为空")
#         # 跳出本次循环,直接进行下一次循环
#     continue
import random

while True:
    random_number = random.randint(100, 1000)
    number = int(input("请输入"))
    if  number > 0:
        if random_number == number:
            print(f"随机数是{random_number},你猜对了")
            break
        elif random_number > number:
            print(f"随机数是{random_number},你猜小了")
        else:
            print(f"随机数是{random_number},你猜大了")
    else:
        print("请输入正确的数字")
        continue
