#导入模块
# import  random
#导入模块设置别名
# import  random as xxx
# import random as r
#导入模块的功能
# from random import randint
#导入模块的功能设置别名 as xxx
# from random import randint as ri
#导入当前模块中的所有功能。import *
from random import *
import  del_test
for i in range(88):
    # print(random.randint(1,99))
    # print(r.randint(1,99))
    # print(randint(1,99))
    # print(ri(1,99))
    print(randint(1,99))



# __all__ 控制 import * 中的功能限制

 # __name__ 表示模块的名称, 当前模块直接运行 输出的结果就是main,如果导入当前的模块,输出的值就是文件名
pr =del_test.score([11,22,600])
print(pr)