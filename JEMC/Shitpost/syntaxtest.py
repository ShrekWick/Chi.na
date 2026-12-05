class cheat:
    def __init__(self, sequence):
        self.sequence = []
    count = 0
    other = 0
    block = False
    active = False
    nextkey = sequence[0]

konami = cheat(['up','down'])

print(konami.sequence)