def generate_pattern(string):
    grammar = {
        'S': ['BA', 'SS'],
        'A': ['a'],
        'B': ['b']
    }
    def can_generate(non_terminal, substring):
        if non_terminal not in grammar:
            return False
        for rule in grammar[non_terminal]:
            if len(rule) == 1 and rule == substring:
                return True
            elif len(rule) == 2:
                mid = len(substring) // 2
                if can_generate(rule[0], substring[:mid]) and can_generate(rule[1], substring[mid:]):
                    return True
        return False

    length = len(string)
    table = [[set() for _ in range(length)] for _ in range(length)]

    for i in range(length):
        for non_terminal, productions in grammar.items():

            for production in productions:
                if production == string[i]:
                    table[i][i].add(non_terminal)

    for span in range(2, length + 1):
        for start in range(length - span + 1):
            end = start + span - 1
            for split in range(start, end):
                for non_terminal, productions in grammar.items():
                    for production in productions:
                        if len(production) == 2:
                            B, C = production
                            if B in table[start][split] and C in table[split + 1][end]:
                                table[start][end].add(non_terminal)

    if 'S' in table[0][length - 1]:
        return "The string follows the pattern 'ba' repeated."
    else:
        return "No specific pattern found."

string = "bababa"
pattern = generate_pattern(string)
print(pattern)
