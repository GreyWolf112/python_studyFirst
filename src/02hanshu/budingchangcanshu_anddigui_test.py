# 不定长参数 *args 不定长位置参数,可以船体多个参数,元组类型
# def students(*args):
#     min_value = min(args)
#     max_value = max(args)
#     agv = sum(args)/len(args)
#     return min_value, max_value, agv
#
# stu1 =students(1,2,3,44,33,55,11,90)
# print(stu1)
from platform import node


# 不定长参数 *args 不定长位置参数,可以船体多个参数,  **kwargs位置不定长参数,字典类型
# def students(*args, **kwargs):
#     # get 获取关键字不定长参数中的key
#     r1 = kwargs.get("round")
#     p = kwargs.get("print")
#     min_value = min(args)
#     max_value = max(args)
#     agv = sum(args) / len(args)
#     # 判断是否为node
#     if r1 is not None:
#         adv_v = round(agv, r1)
#     if p:
#         print(f"yuanshi:{args}")
#     return min_value, max_value, adv_v
#
#
# stu1 = students(1, 2, 3, 44, 33, 55, 11, 90, round=2, print=True)
# print(stu1)


# def add(x, y):
#     return x + y
#
#
# def sub(x, y):
#     return x - y
#
# # 传入的参数可以是普通参数,也可以传递特殊参数(函数)
# def c(x, y, occ):
#     """
#     两个数之间做运算
#     :param x: 第一个数
#     :param y: 第二个数
#     :param occ: 函数调用
#     :return: 返回计算的结果
#     """
#     return occ(x, y)
#
# #add调用函数本身
# s = c(10, 30, add)
# print(s)

#匿名函数,使用场景,只调用一次,且无复杂的逻辑
#lambda 关键字,x,y为传递的参数,: x*y 返回的结果

# chen = lambda x,y:x*y
#
# print(chen(10,20))


# lange =["dsf","wer","ewqe","a","GGGG","LIH"]
# #sort 按照字母的大小排列,大写优先, sort用key的函数方法进行再次排序
# lange.sort(key= lambda  item:len(item))
# print(lange)



#案例 递归

#当前函数计数操作
"""
10 =10*9          
9 =9*8
8 =8*7
7 =7*6
6 =6*5
5 =5*4       5=5*24 
4 =4*3       4 =4*6 =24
3 =3*2       3=3*2 =6      
2 =2*1       2 =2*1 =2
1            1
"""

# def jc(n):
#     #递归需要有一个终结点,要不然就会陷入死循环
#     if n ==1:
#         return 1
#     #递归操作 逐步减一
#     return  n* jc(n-1)
#
# print(jc(10))


#函数注解

#类型注解, -> dict[str,float |str] 返回值的类型
def di(name:str,age:int,city:str,score:float,job:str)-> dict[str,float |str]:
    print(f"注册成功:{name},{age},{city},{score},{job}")
    return {"name":name,"age":age,"city":city,"score":score,"job":job}

s=di("wangzas ",11, "bai",88,"IT")
print(s)