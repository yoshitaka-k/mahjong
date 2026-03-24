from mahjong.setting import _COLOR


# ##################################################
# input
def prompt(text, color_name='cyan'):
    """ユーザーからの入力を受け付ける（色付き）"""
    color_code = _COLOR.get(color_name, _COLOR['reset'])
    return input(f'{color_code}{text}{_COLOR["reset"]}')


# ##################################################
# print
def cprint(text, color_name='reset', end='\n'):
    color_code = _COLOR.get(color_name, _COLOR['reset'])
    print(f'{color_code}{text}{_COLOR["reset"]}', end=end)

def info(text, end='\n'):
    """一般的なメッセージやプレイヤーのターンなど"""
    cprint(text, 'cyan', end=end)

def system(text, end='\n'):
    """ゲームの進行情報（ツモ、ドラ、状態など）"""
    cprint(text, 'green', end=end)

def error(text, end='\n'):
    """エラーや中断などの目立つ情報"""
    cprint(text, 'red', end=end)

def alert(text, end='\n'):
    """重要な警告やイベント（ポン・カン、アガリなど）"""
    cprint(text, 'yellow', end=end)

def debug(text, end='\n'):
    """デバッグ情報"""
    cprint(text, 'gray', end=end)


# ##################################################
# ゲーム開始状況
def _player_name(current):
    if current == 0:
        player_name = 'User'
    else:
        player_name = 'CPU '+str(current)
    return player_name

def _player_color(current):
    return 'green' if current == 0 else 'magenta'

def setup_info(item, text, color_name='cyan', end='\n'):
    color_code = _COLOR.get(color_name, _COLOR['reset'])
    print(f'{color_code}# {item}: {_COLOR["reset"]}{text}', end=end)

def num_player(player_member, color_name='cyan'):
    setup_info('プレイ人数', player_member, color_name)

def dice(dice_pip, color_name='cyan'):
    setup_info('サイの目', dice_pip, color_name)

def dice_role(current, color_name='cyan'):
    setup_info('サイ振り', _player_name(current), color_name)

def chicha(current, color_name='cyan'):
    setup_info('起家', _player_name(current), color_name)

def dora(dora_hai, color_name='cyan'):
    setup_info('ドラ', dora_hai, color_name)


# ##################################################
# ターン情報
def turn_info(turn, current, yama, dora, score, color_name='yellow', end='\n'):
    color_code = _COLOR.get(color_name, _COLOR['reset'])
    reset = _COLOR['reset']
    
    print(f'{color_code}# TURN: {reset}{turn}{color_code} / This PLAYER: {reset}{_player_name(current)}', end=end)
    print(f'{color_code}# ヤマ牌: {reset}{yama}{color_code} / ドラ表示牌: {reset}{dora}', end=end)
    print(f'{color_code}# 点数: {reset}{score}', end=end)


# ##################################################
# プレイヤーごとの情報
def player_info(item, text, color_name='green', end='\n'):
    color_code = _COLOR.get(color_name, _COLOR['reset'])
    print(f'{color_code}# {item}: {_COLOR["reset"]}{text}', end=end)

def tumo(current, text):
    player_info('ツモ', text, _player_color(current))

def janto(current, text):
    player_info('雀頭', text, _player_color(current))

def kotu(current, text):
    player_info('刻子', text, _player_color(current))

def juntu(current, text):
    player_info('順子', text, _player_color(current))

def tehai(current, text):
    player_info('配牌', text, _player_color(current))

def furo(current, furo):
    player_info('副露', furo, _player_color(current))

def drop_hai(current, hai):
    player_info('捨牌', hai, _player_color(current))

def kawa(current, hai):
    player_info('河', hai, _player_color(current))
