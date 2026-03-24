import random


def run_cpu_turn(current, player, console):
    """CPUの打牌処理"""
    tehai = player.get_tehai()

    # ひとまずランダム打牌
    r = random.randint(0, len(tehai) - 1)

    # なんちゃってシンキング中
    # TODO 実際に何の牌を切るか処理をして、シンキング中をきちんと実装する
    console.thinking(f'CPU {current} is Thinking', duration=random.randint(2,4), color_name='magenta')

    hai = player.pop(r)
    player.set_kawa(hai)

    console.drop_hai(current, hai)
    console.kawa(current, player.get_kawa())

    return hai
