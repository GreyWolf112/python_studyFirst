def student_info(name,age,class_mate):
    print(f"注册成功 姓名:{name},年龄:{age},班级:{class_mate}")
    return { "name":name,"age":age,"class_mate":class_mate}

#关键字参数,和位置参数,
#位置参数需要和形参进行一一对应,顺序不能乱
#关键字参数需要顺序可以乱,但是key需要和形参名字一致
#两者混用的时候 位置参数一定在前面,关键字参数在后面
#参数分割符 /,*
#/ 在/之前的参必须使用位置参数传递
#* 在*之后的参数必须使用关键字参数传递
stu1 =student_info("王五",class_mate="wuban",age=20)
print(stu1)