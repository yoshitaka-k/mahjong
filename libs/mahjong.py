from mahjong.setting import _NUM_OF_PLAYER
from mahjong.setting import _COLOR
from modules import console
import random


class Mahjong:
    """麻雀クラス"""

    __yama__ = []
    __wanpai__ = []
    __dora__ = []


    def __init__(self):
        """初期化"""
        __yama__ = []
        __wanpai__ = []
        __dora__ = []


    def dice(self):
        """サイ振り"""
        dice = [
            random.randrange(1, 7),
            random.randrange(1, 7)
        ]
        return sum(dice)


    def chicha(self, dice):
        """サイ振り・起家決め"""
        console.dice(dice)

        j = 0
        for i in range(1, (dice+1)):
            j = i

            while j > _NUM_OF_PLAYER:
                j = j - _NUM_OF_PLAYER

        console.dice_role('PLAYER'+str(j))
        return j


    def init_yama(self):
        """山積み"""
        yama = []

        for i in range(9):
            yama.extend(['m'+str(i+1)] * 4)
            yama.extend(['p'+str(i+1)] * 4)
            yama.extend(['s'+str(i+1)] * 4)

        yama.extend(['E'] * 4)
        yama.extend(['N'] * 4)
        yama.extend(['W'] * 4)
        yama.extend(['S'] * 4)

        yama.extend(['hk'] * 4)
        yama.extend(['ht'] * 4)
        yama.extend(['tn'] * 4)

        for i in range(5):
            random.shuffle(yama)

        self.__yama__ = yama


    def init_wanpai(self):
        """王牌"""
        for i in range(14):
            self.__wanpai__.append(self.__yama__.pop(0))


    def get_yama(self):
        """ヤマ取得"""
        return self.__yama__


    def get_wanpai(self):
        """王牌取得"""
        return self.__wanpai__


    def set_dora(self):
        """ドラ表示牌設定"""
        self.__dora__ = self.__wanpai__.pop(0)


    def get_dora(self):
        """ドラ表示牌取得"""
        return self.__dora__


    def draw(self):
        """ツモ"""
        hai = None

        if len(self.__yama__) > 0:
            hai = self.__yama__.pop(0)

        return hai


    def check_pon(self, current, tehai, hai):
        """ポン確認"""
        if tehai.count(hai) == 2:
            if current == 1:
                value = console.prompt('ポンしますか？[y/N]: ', 'red')
                if value == '' or value == 'n' or value == 'N':
                    return False
                else:
                    return True
            else:
                pass


    def check_chii(self, current, tehai, hai):
        """チー確認"""
        pass


    def check_kan(self, current, tehai, hai):
        """カン確認"""
        if tehai.count(hai) == 3:
            if current == 1:
                value = console.prompt('カンしますか？[y/N]: ', 'red')
                if value == '' or value == 'n' or value == 'N':
                    return False
                else:
                    return True
            else:
                pass
