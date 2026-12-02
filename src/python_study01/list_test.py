# list1=[1,"djsj","1"]
#
# print(list1)
# list1[0]=123
# print(list1)
# del list1[2]
# print(list1)
# 切片  [] 从哪里开始:截止到哪里:每几个截取 步长
# list2 = [1,3,4,5,6,7,7,8,8,8,"j"]
#
# print(list2[1:8:3])
# print(list2[::3])
#
# list2 = [1,3,4,5,6,7,7,8,8,8,"j"]
# list2.append(100)    #在末尾新增一个数据
# print(list2)
#
# list2.insert(3,"jjj")  #在指定索引之前添加数据
# print(list2)
#
# list2.remove(1)  #删除指定的数据
# print(list2)
#
# list2.pop() # 删除最后一个数据
# print(list2)
#
# list2.pop(5) #删除指定索引的数据
# print(list2)
#
# list2.reverse()  #反转
# print(list2)
#
# list2.pop(-3)
# print(list2)
# list2.pop(-9)
# print(list2)
#
# list2.sort() #排序
# print(list2)
#
# # list2.count(8)
# print(list2.count(8))  #查询元素个数


# list3 = []
#
# for i in range(10):
#     num = int(input("请输入~"))
#     list3.append(num)  # 将数据添加进入在表中
# list3.sort()  # 排序
# print(list3)
# print(f"最小值是:{min(list3)}")
# print(f"最大值是:{max(list3)}")
# print(f"最小值是:{min(list3)}")
# print(f"平均值:{sum(list3) / len(list3)}")



#列表合并去重

# list1 =[23,44,55,6,7,88,99]
# list02 =[23,55,33,77,99,22,11]

# 方式一:两个列表直接相加

# list1 = list1+list02
# print(list1)

#方法二:循环

# for item in list02:
#     list1.append(item)
# print(list1)

# 方案三:解包
# * 分解列表中每一个元素,
# list03 = [*list1,*list02]
# list1 =list03
# print(list1)
#
# #去重
# new_list =[]
#
# for i in list1:
#     # 判断当前元素是否在列表中,如果不在就进行添加
#     if i not in new_list:
#         new_list.append(i)
# print(new_list)


#列表推倒式的语法
# 方案一 ;常规写法, 先定义空数组,然后进行循环
# list03 =[]
# for i in range(1,31):
#     list03.append(i**2)
# print(list03)

#方案二:列表推倒式
# [ i 表达式具体做什么操作  for 循环条件] ,组成新的列表
#计算平方和
# list03 =[i**2 for i in range(1,31)]
# print(list03)

num_list =[22,33,24,45,213,3453,1232,345]
# [ s 表达式具体做什么操作  for 循环条件 if 判断当前条件是否满足才会添加进入到新表中  ]
list04 = [s **2  for s in num_list if s % 2 ==1]
print(list04)