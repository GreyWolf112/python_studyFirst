# # #不可以重复,有重复的元素会自动覆盖掉之前的元素,不可以根据索引去获取值,只能通过key获取value,key只能是不可变类型,valve可以是任意类型
# # student_score ={"wangke":66,"wangwu":99}
# # #修改字典中的数据
# # student_score["wangke"] =103
# # print(student_score)
# # #删除字典中的数据
# # del  student_score["wangke"]
# # print(student_score)
#
#
# student_info = {"账务": 33, "张三": 66, "蓝蓝": 78, "来了": 99, "解决": 123, "藏克": 77}
# # 字典中添加数据
# student_info["暖暖"] = 788
# print(student_info)
# # 修改数据  判断字典有没有当前key
# student_info["账务"] = 89
# print(student_info)
#
# # 查询
# print(student_info["张三"])
# # get 查询当前key的value
# print(student_info.get("张三"))
# # 获取字典中所有的key
# print(student_info.keys())
# # 遍历字典中所有的key,输出key和value的值
# for key in student_info.keys():
#     print(f"{key}-----{student_info[key]}")
# # 可以直接通过字典名进行遍历
# for k in student_info:
#     print(f"{k}-----{student_info[k]}")
# # 遍历字典中所有的value值
# for value in student_info.values():
#     print(value)
# # 获取字典中所有键值数据
# for k, v in student_info.items():
#     print(f"{k}-----{v}")
#
# # 删除
# # del student_info["账务"]
# # print(student_info)
# # 使用字典中pop方法名进行删除操作,返回一个删除的valve值
# info = student_info.pop("张三")
# print(info)
# print(student_info)
#

menu = """
########### 购物车系统 ##########
#         1. 添加购物车         #
#         2. 修改购物车         #
#         3. 删除购物车         #
#         4. 查询购物车         #
#         5. 退出购物车         #
###############################
"""
print("欢迎光临~")
shopping_menu = {}

while True:

    print(menu)
    shopping_input = input("请输入您的操作(1-5之间)")
    match shopping_input:
        case "1":
            # 添加购物车
            goods = input("请输入需要添加的商品~")
            if goods not in shopping_menu:
                price = input("请输入价格~")
                num = input("请输入数量~")
                shopping_menu[goods] = {"price": price, "num": num}
                print("添加成功~")
            else:
                print("商品已经存在,请重新输入~")
                continue
        case "2":
            # 修改购物车
            goods = input("请输入修改的商品~")
            if goods in shopping_menu:
                price = input("请输入价格~")
                num = input("请输入数量~")
                shopping_menu[goods] = {"price": price, "num": num}
                print("修改成功~")

            else:
                print("商品不存在,请重新输入~")
                continue
        case "3":
            goods = input("请输入删除的商品~")
            if goods in shopping_menu:
                delete = shopping_menu.pop(goods)
                print("删除成功")
            else:
                print("输入的商品不存在,请重新输入~")
                continue
        case "4":
            #查询商品,循环商品中的key
            for shopping_info, v in shopping_menu.items():
                print(f"商品名称是:{shopping_info}")
                # #通过key来获取value
                # goods_name =shopping_menu[shopping_info]
                # print(f"商品名称是:{shopping_info},商品价格是:{goods_name["price"]}, 商品数量是:{goods_name["num"]}")
                for k, v in v.items():
                    print(f"商品的价格是:{v}")

        case "5":
            print("欢迎下次光临~")
            break;
        case _:
            print("输入有误,请重新输入~")
            continue

# d1 ={ "name":{"id":123,"score":99.8},"price":{"id":1234,"score":105}}
#
# for info in d1:
#    name = d1[info]
#    print(f"name:{info},price:{name["id"]},score:{name["score"]}")

# d3 = {"student": {"name": "张三", "age": 21, "height": 182}, "score": {"name": "zhangsan", "age": 90, "height": 99}}
# for ss in d3:
#     key = d3[ss]
#     print(f"key:{ss},name:{key["name"]},age:{key["age"]},height:{key["height"]}")
#
# d4 = {"student": {"name": "张三", "age": 21, "height": 182}, "score": {"math": 99, "yuwen": 90, "english": 99}}
#
# for out, inp in d4.items():
#     print(f"out:{out}")
#     for s,f in inp.items():
#         print(f"s:{s}:{f}")

# d4 = {
#     "student": {"name": "张三", "age": 21, "height": 182},
#     "score": {"yuwen": 88, "math": 90, "english": 99}
# }
#
# for outer_key, outer_val in d4.items():
#     print(f"外层key：{outer_key}")
#     # 再遍历内层字典
#     for inner_k, inner_v in outer_val.items():
#         print(f"  {inner_k} : {inner_v}")

















# d6 = {"student": {"name": "张三", "age": 21, "height": 182},
#       "score": {"name": "zhangsan", "age": 90, "height": 99},
#                 "renping": {"hao": 99, "buhao": "yidianbuhao"}
#       }
# for k,v in d6.items():
#     print(f"{k}")
#     for ink,inv in v.items():
#         print(f"{ink}:{inv}")


























