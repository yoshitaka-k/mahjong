from .tehai_split import tehai_split
import collections
from modules import console

# 対子確認
def toitsu(tehai):
    tehai_copy = tehai.copy()
    split_hai =  tehai_split(tehai_copy)
    toitsu_list = __check_toitsu(split_hai)

    console.system('対子: '+str(toitsu_list))

    return toitsu_list

# 対子確認処理
def __check_toitsu(split_hai):
    result = []

    for i in split_hai:
        cnt_list = collections.Counter(i)

        if 2 in cnt_list.values():
            for k in cnt_list:
                if cnt_list[k] == 2:
                    result.append(k)

    return result
