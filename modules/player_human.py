import readline


def _set_readline(tehai):
    """readlineの設定"""
    def completer(text, state):
        # 現在の手牌から、入力途中の文字列に一致する候補を返す
        options = [t for t in sorted(set(tehai)) if t.startswith(text)]
        if state < len(options):
            return options[state]
        return None

    # readlineのタブ補完を設定（Macのlibeditにも対応）
    if readline.__doc__ and 'libedit' in readline.__doc__:
        readline.parse_and_bind("bind ^I rl_complete")
    else:
        readline.parse_and_bind("tab: complete")
    readline.set_completer(completer)


def run_human_turn(current, player, console):
    """ユーザーの打牌処理"""
    tehai = player.get_tehai()
    console.kawa(current, player.get_kawa())

    _set_readline(tehai)

    value = ''
    while value not in tehai:
        value = console.prompt(f'$ Enter an Hai (Default: {tehai[-1]}) >> ', 'white')

        # 空エンターはツモ切り
        if value == '':
            hai = player.pop(len(tehai) - 1)
            player.set_kawa(hai)
            break

        try:
            tehai.index(value)
        except ValueError:
            console.error('入力が正しくありません。')

    readline.set_completer(None)

    if value != '':
        hai = player.pop(tehai.index(value))
        player.set_kawa(hai)

    console.drop_hai(current, hai)
    console.kawa(current, player.get_kawa())

    return hai
