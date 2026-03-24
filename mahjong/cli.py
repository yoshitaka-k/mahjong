from mahjong.setting import _NUM_OF_PLAYER
from mahjong.setting import _INIT_SCORE
from mahjong.setting import _COLOR
import random, libs, readline
import modules
from modules import console


# 変数
_TURN = 0

_CHIICHA_P = 0

_MAHJONG = None

# プレイヤー
_PLAYER1 = None
_PLAYER2 = None
_PLAYER3 = None
_PLAYER4 = None


def run_player(current):
    tehai = globals()['_PLAYER'+str(current)].get_tehai()
    """プレイヤー処理"""

    # CPU処理
    if current != 1:
        # とりあえず適当に切り
        r = random.randint(0, len(tehai)-1)
        hai = globals()['_PLAYER'+str(current)].pop(r)
        globals()['_PLAYER'+str(current)].set_kawa(hai)

        console.drop_hai(current, hai)
        console.kawa(current, _PLAYERS[current].get_kawa())

    # プレイヤー処理
    else:
        console.kawa(current, _PLAYERS[current].get_kawa())

        def completer(text, state):
            # 現在の手牌（tehai）から、入力途中の文字列に一致するものを候補にする
            options = [t for t in sorted(set(tehai)) if t.startswith(text)]
            if state < len(options):
                return options[state]
            else:
                return None

        # readlineのタブ補完を設定（Macのlibeditにも対応）
        if readline.__doc__ and 'libedit' in readline.__doc__:
            readline.parse_and_bind("bind ^I rl_complete")
        else:
            readline.parse_and_bind("tab: complete")
        readline.set_completer(completer)

        # ツモ切り用の牌（tehaiの最後の要素）を参照
        default_hai = tehai[-1]

        # 捨て牌選択
        value = ''
        while (value in tehai) == False:
            value = console.prompt(f'$ Enter an Hai (Default: {default_hai}): ', 'white')

            # 空エンターツモ切り
            if value == '':
                hai = _PLAYER1.pop(len(tehai)-1)
                _PLAYER1.set_kawa(hai)
                break

        readline.set_completer(None)

        if value != '':
            hai = _PLAYER1.pop(tehai.index(value))
            _PLAYER1.set_kawa(hai)

        console.drop_hai(current, hai)
        console.kawa(current, _PLAYERS[0].get_kawa())

    return hai


def haipai():
    """配牌"""
    yama = _MAHJONG.get_yama()

    # 取る順番
    pliyer_list = []
    for i in range(_NUM_OF_PLAYER):
        p = _CHIICHA_P + i
        if p > _NUM_OF_PLAYER:
            p = p - _NUM_OF_PLAYER
        pliyer_list.append(p)

    # 12枚
    for l in range(3):
        for p in pliyer_list:
            for l in range(4):
                globals()['_PLAYER'+str(p)].set_hai(yama.pop(0))

    # 13枚
    for p in pliyer_list:
        globals()['_PLAYER'+str(p)].set_hai(yama.pop(0))

        # 14枚
        if p == _CHIICHA_P:
            globals()['_PLAYER'+str(p)].set_hai(yama.pop(0))


def run():
    """ゲーム処理"""
    global _MAHJONG, _TURN

    current = _CHIICHA_P
    tehai = _PLAYER1.get_tehai()

    draw_hai = None

    try:
        while True:
            _TURN = _TURN + 1

            # 2ターン目以上ツモ
            if _TURN > 1:
                draw_hai = _MAHJONG.draw()


            score = f'{globals()['_PLAYER'+str(current)].get_score():,}'
            console.turn_info(_TURN, current, len(_MAHJONG.get_yama()), _MAHJONG.get_dora(), score)

            console.system('------------------------------')

            if _TURN > 1:
                console.tumo(current, draw_hai)

                if draw_hai is None:
                    console.system('流局しました。')
                    return
                else:
                    globals()['_PLAYER'+str(current)].set_hai(draw_hai)

            tehai = globals()['_PLAYER'+str(current)].get_tehai()
            console.tehai(current, tehai)

            # 手牌確認
            mentsu_list = modules.check_mentsu(tehai)
            mentsu_num = modules.number_of_mentsu(mentsu_list)

            console.janto(current, mentsu_list[0])
            console.kotu(current, mentsu_list[1])
            console.juntu(current, mentsu_list[2])

            console.furo(current, _PLAYERS[current].get_meld())

            console.debug('mentsu num: '+str(mentsu_num))
            if mentsu_num == 5:
                console.alert('メンゼンツモ！')

            # プレイヤー処理
            sutehai = run_player(current)
            tehai = globals()['_PLAYER'+str(current)].get_tehai()

            globals()['_PLAYER'+str(current)].repai()

            # ポン確認
            if _MAHJONG.check_pon(current, tehai, sutehai):
                globals()['_PLAYER'+str(current)].set_meld('p', sutehai)
                current = 1

            # チー確認
            elif _MAHJONG.check_chii(current, tehai, sutehai):
                globals()['_PLAYER'+str(current)].set_meld('c', sutehai)
                current = 1

            # カン確認
            elif _MAHJONG.check_kan(current, tehai, sutehai):
                globals()['_PLAYER'+str(current)].set_meld('k', sutehai)
                current = 1

            else:
                current = current + 1
                if current > _NUM_OF_PLAYER:
                    current = 1

            console.system('------------------------------')

    except KeyboardInterrupt:
        console.error('\n入力中断')


def setup():
    """ゲーム準備"""
    global _MAHJONG, _TURN

    # ヤマ積む
    _MAHJONG.init_yama()

    # 王牌
    _MAHJONG.init_wanpai()

    # 配牌
    haipai()

    for i in range(_NUM_OF_PLAYER):
        # 河初期化
        globals()['_PLAYER'+str(i+1)].init_kawa()

        # 理牌
        globals()['_PLAYER'+str(i+1)].repai()

    # ドラ
    _MAHJONG.set_dora()
    console.dora(str(_MAHJONG.get_dora()))

    # ターン数
    _TURN = 0


def init():
    """初期化"""
    global _MAHJONG, _CHIICHA_P

    _MAHJONG = libs.Mahjong()

    # プレイヤー
    for i in range(_NUM_OF_PLAYER):
        globals()['_PLAYER'+str(i+1)] = libs.Player()
        globals()['_PLAYER'+str(i+1)].set_score(_INIT_SCORE)


    # サイ振り決め
    dice = _MAHJONG.dice()

    dice_player = _MAHJONG.chicha(dice)

    # 起家決め
    dice = _MAHJONG.dice()

    c = _MAHJONG.chicha(dice)

    c = c + dice_player - 1
    if c > _NUM_OF_PLAYER:
        c = c - _NUM_OF_PLAYER
    _CHIICHA_P = c

    console.chicha(_CHIICHA_P)


def main():
    """処理開始"""
    console.system('==============================')
    console.num_player(str(_NUM_OF_PLAYER) +'人')

    # 初期化
    init()

    # ゲーム準備
    setup()

    console.system('==============================')

    # ゲーム処理
    run()
