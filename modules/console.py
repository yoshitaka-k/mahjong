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
def setup_info(item, text, color_name='cyan', end='\n'):
    color_code = _COLOR.get(color_name, _COLOR['reset'])
    print(f'{color_code}#{item}: {_COLOR["reset"]}{text}', end=end)

def num_player(text):
    setup_info('プレイ人数', text)

def dice(text):
    setup_info('サイの目', text)

def dice_role(text):
    setup_info('サイ振り', text)

def chicha(text):
    setup_info('起家', text)

def dora(text):
    setup_info('ドラ', text)


# ##################################################
# ターン情報
def turn_info(turn, current, yama, dora, score, color_name='yellow', end='\n'):
    color_code = _COLOR.get(color_name, _COLOR['reset'])
    reset = _COLOR['reset']
    print(f'{color_code}# TURN: {reset}{turn}{color_code} / This PLAYER: {reset}{current}', end=end)
    print(f'{color_code}# ヤマ牌: {reset}{yama}{color_code} / ドラ表示牌: {reset}{dora}', end=end)
    print(f'{color_code}# PLAYER{current} 点数: {reset}{score}', end=end)


# ##################################################
# プレイヤーごとの情報
def player_info(item, text, color_name='green', end='\n'):
    color_code = _COLOR.get(color_name, _COLOR['reset'])
    print(f'{color_code}#{item}: {_COLOR["reset"]}{text}', end=end)

def tumo(text):
    player_info('ツモ', text)

def janto(text):
    player_info('雀頭', text)

def kotu(text):
    player_info('刻子', text)

def juntu(text):
    player_info('順子', text)

def tehai(current, text):
    player_info('PLAYER'+str(current)+' 手牌', text)