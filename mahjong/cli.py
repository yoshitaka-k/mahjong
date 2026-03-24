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
_PLAYERS = [None, None, None, None]


def run_player(current):
    """プレイヤー処理"""
    tehai = _PLAYERS[current].get_tehai()

    # CPU処理
    if current != 0:
        # とりあえず適当に切り
        r = random.randint(0, len(tehai)-1)
        hai = _PLAYERS[current].pop(r)
        _PLAYERS[current].set_kawa(hai)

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
            value = console.prompt(f'$ Enter an Hai (Default: {default_hai}) >> ', 'white')

            # 空エンターツモ切り
            if value == '':
                hai = _PLAYERS[current].pop(len(tehai)-1)
                _PLAYERS[current].set_kawa(hai)
                break

            else:
                try:
                    tehai.index(value)
                except ValueError:
                    console.error('入力が正しくありません。')

        readline.set_completer(None)

        if value != '':
            hai = _PLAYERS[1].pop(tehai.index(value))
            _PLAYERS[1].set_kawa(hai)

        console.drop_hai(current, hai)
        console.kawa(current, _PLAYERS[0].get_kawa())

    return hai


def haipai():
    """配牌"""
    yama = _MAHJONG.get_yama()

    # 取る順番
    player_list = []
    for i in range(_NUM_OF_PLAYER):
        p = _CHIICHA_P + i
        if p > _NUM_OF_PLAYER:
            p = p - _NUM_OF_PLAYER
        player_list.append(p)

    # 12枚
    for l in range(3):
        for i, p in enumerate(player_list):
            for l in range(4):
                _PLAYERS[i].set_hai(yama.pop(0))

    # 13枚
    for i, p in enumerate(player_list):
        _PLAYERS[i].set_hai(yama.pop(0))

        # 14枚
        if p == _CHIICHA_P:
            _PLAYERS[i].set_hai(yama.pop(0))


def run():
    """ゲーム処理"""
    global _MAHJONG, _TURN

    current = _CHIICHA_P
    tehai = _PLAYERS[current].get_tehai()

    draw_hai = None

    try:
        while True:
            _TURN = _TURN + 1

            # 2ターン目以上ツモ
            if _TURN > 1:
                draw_hai = _MAHJONG.draw()

            console.debug(_PLAYERS)
            console.debug('current: '+str(current))

            score = f'{_PLAYERS[current].get_score():,}'
            console.turn_info(_TURN, current, len(_MAHJONG.get_yama()), _MAHJONG.get_dora(), score)

            console.system('------------------------------')

            if _TURN > 1:
                console.tumo(current, draw_hai)

                if draw_hai is None:
                    console.system('流局しました。')
                    return
                else:
                    _PLAYERS[current].set_hai(draw_hai)

            tehai = _PLAYERS[current].get_tehai()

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
            tehai = _PLAYERS[current].get_tehai()

            _PLAYERS[current].repai()

            # ポン確認
            if _MAHJONG.check_pon(current, tehai, sutehai):
                _PLAYERS[current].set_meld('p', sutehai)
                current = 0

            # チー確認
            elif _MAHJONG.check_chii(current, tehai, sutehai):
                _PLAYERS[current].set_meld('c', sutehai)
                current = 0

            # カン確認
            elif _MAHJONG.check_kan(current, tehai, sutehai):
                _PLAYERS[current].set_meld('k', sutehai)
                current = 0

            else:
                current = current + 1
                if current >= _NUM_OF_PLAYER:
                    current = 0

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

    for i in range(_NUM_OF_PLAYER-1):
        # 河初期化
        _PLAYERS[i].init_kawa()

        # 理牌
        _PLAYERS[i].repai()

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
        _PLAYERS[i] = libs.Player()
        _PLAYERS[i].set_score(_INIT_SCORE)

    # サイ振り決め
    dice = _MAHJONG.dice()

    dice_player = _MAHJONG.chicha(dice)

    # 起家決め
    dice = _MAHJONG.dice()

    chicha_player = _MAHJONG.chicha(dice)

    chicha_player = chicha_player + dice_player
    if chicha_player >= _NUM_OF_PLAYER:
        chicha_player = chicha_player - _NUM_OF_PLAYER
    _CHIICHA_P = chicha_player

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
