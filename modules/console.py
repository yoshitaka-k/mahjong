import sys
import time
import itertools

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


def thinking(message="Thinking", duration=1.0, color_name='cyan'):
    """グルグル回るスピナーを表示（思考中の演出）"""
    color_code = _COLOR.get(color_name, _COLOR['reset'])
    reset = _COLOR['reset']
    
    spinner_chars = itertools.cycle(['|', '/', '-', '\\'])
    end_time = time.time() + duration
    
    while time.time() < end_time:
        sys.stdout.write(f'\r{color_code}{message} {next(spinner_chars)}{reset}')
        sys.stdout.flush()
        time.sleep(0.1)
        
    # 表示をクリア
    sys.stdout.write(f'\r{" " * (len(message) + 3)}\r')
    sys.stdout.flush()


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

def dice_role(role_player, dice_pip, current, color_name='cyan', end='\n'):
    color_code = _COLOR.get(color_name, _COLOR['reset'])
    role_player = _player_name(role_player)
    current = _player_name(current)
    print(f'{color_code}# サイ振り: {_COLOR["reset"]}{role_player}{color_code} >> サイの目: {_COLOR["reset"]}{dice_pip}{color_code} >> {_COLOR["reset"]}{current}', end=end)

def temp_chicha(current, color_name='cyan'):
    setup_info('仮起家', _player_name(current), color_name)

def chicha(current, color_name='cyan'):
    setup_info('起家', _player_name(current), color_name)

def dora(dora_hai, color_name='cyan'):
    setup_info('ドラ', dora_hai, color_name)


# ##################################################
# ターン情報
def turn_info(turn, current, yama, dora, wind, score, color_name='yellow', end='\n'):
    color_code = _COLOR.get(color_name, _COLOR['reset'])
    reset = _COLOR['reset']
    
    print(f'{color_code}# TURN: {reset}{turn}{color_code} / This PLAYER: {reset}{_player_name(current)}', end=end)
    print(f'{color_code}# ヤマ牌: {reset}{yama}{color_code} / ドラ表示牌: {reset}{dora}', end=end)
    print(f'{color_code}# 自風: {reset}{wind}{color_code} / 点数: {reset}{score}', end=end)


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
