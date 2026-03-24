import re


class Player:
    """プレイヤークラス"""

    __score__ = 0
    __wind__ = ''
    __tehai__ = []
    __kawa__ = []
    __meld__ = []


    def __init__(self):
        """初期化"""
        self.__score__ = 0
        self.__wind__ = ''
        self.__tehai__ = []
        self.__kawa__ = []
        self.__meld__ = [
            [], [], [], []
        ]


    def set_wind(self, wind):
        """自風設定"""
        self.__wind__ = wind


    def get_wind(self):
        """自風取得"""
        return self.__wind__


    def set_score(self, score):
        """スコア設定"""
        self.__score__ = score


    # スコア取得
    def get_score(self):
        """スコア取得"""
        return self.__score__


    def set_hai(self, hai):
        """牌追加"""
        if type(hai) is str:
            self.__tehai__.append(hai)
        elif type(hai) is list:
            self.__tehai__.extend(hai)



    def get_tehai(self, index=None):
        """牌取得"""
        if index is None:
            return self.__tehai__
        else:
            return self.__tehai__[index]


    def pop(self, index):
        """捨牌"""
        return self.__tehai__.pop(index)


    def sort(self):
        """理牌"""
        pass


    def init_kawa(self):
        """河初期化"""
        self.__kawa__ = []


    def set_kawa(self, hai):
        """河追加"""
        if type(hai) is str:
            self.__kawa__.append(hai)
        elif type(hai) is list:
            self.__kawa__.extend(hai)


    def get_kawa(self):
        """河取得"""
        return self.__kawa__


    def set_meld(self, meld_type, hai):
        """副露設定"""
    
        # ポン
        if meld_type == 'p':
            index = [i for i, x in enumerate(self.__tehai__) if x == hai]
            pass

        # チー
        elif meld_type == 'c':
            pass

        # カン
        elif type == 'k':
            index = [i for i, x in enumerate(self.__tehai__) if x == hai]
            pass

    def get_meld(self):
        """副露取得"""
        return self.__meld__

    def repai(self):
        """理牌"""
        tehai = []
        m = []
        p = []
        s = []
        k1 = []
        k2 = []
        k3 = []
        k4 = []
        j1 = []
        j2 = []
        j3 = []

        tehai = self.__tehai__
        tehai.sort()

        length = len(tehai)
        for i in range(length):
            if re.search('^m[0-9]', tehai[0]):
                m.append(tehai.pop(0))
            elif re.search('^p[0-9]', tehai[0]):
                p.append(tehai.pop(0))
            elif re.search('^s[0-9]', tehai[0]):
                s.append(tehai.pop(0))
            elif tehai[0] == 'E':
                k1.append(tehai.pop(0))
            elif tehai[0] == 'N':
                k2.append(tehai.pop(0))
            elif tehai[0] == 'W':
                k3.append(tehai.pop(0))
            elif tehai[0] == 'S':
                k4.append(tehai.pop(0))
            elif tehai[0] == 'hk':
                j1.append(tehai.pop(0))
            elif tehai[0] == 'ht':
                j2.append(tehai.pop(0))
            elif tehai[0] == 'tn':
                j3.append(tehai.pop(0))

        self.__tehai__ = m + p + s + k1 + k2 + k3 + k4 + j1 + j2 + j3
