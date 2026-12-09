ORDER = ["r", "o", "y", "g", "b", "v"]
ORDER_LEN = len(ORDER)

INPUT_STRING = "vygyrrvgvggvyogooyvgrygvygyyyygvyyvgogyyrgvrggoyyvgvgvrovvygoyrygroggyvgvoyyorggoygovgygvgygvyrvyrryyvyvgyyorvvyyvrygvvvvyggvggygvovygogyvyvovyoyggvrvgvvggyogvvooyryyggyvyygrgygvgvgryyyyvvvyogrvyyoggyyvvovrvygrvyvgrgrvvovvygrrvogrgggryyvggvyggogyoryvgyyvovvggyvgvyoogygroyvvggyoyvgvoogvgyyygrgyvvrrgoovgyggogryryvgygvyrgvorygyyogggovyyyyvyvgyvgyvygoovgvooryroyygvvvvovgoyyygvyrovrvggovvgooyygovyovgyrgyyvygyovoygvyvggoyrygrygoryrvryvvyrryoygggovvyyvgogyyyovvygvygggyoyyvvryyvyggvrygyvgoyygvvgogvvooyvyyygyvvvvoovvvgrvgvgyvgvygvyyvvvgoyyoygovgvrgygggroygyoooyvrggvoyggyvrvvyryyoyygvyvgroyvyvoyovrvvvvvyygyvvrvyygrvvryvrovvoyoyyooyygggvvrrgygvvvygyoyyyyovggyvyyyvvvryogyygyvggvgoyrggyyyoorvygyvgogyrggggggyroogvgygvgggyyyyrovoygovrrrggggyyvvrvgygyyvvvvvyoggryrogyvrgvygrggrryyrvvogvgggyvvygoryygogovgyyyooyvvyggyrgryogvoyvryggovvvrrrgyggvrrgryyoryvgryoyyvyvvoovygvrgvooygyvyyryvgvvyrvvyygrrrygoryrvgvorvroyrvygggyygyvyyyrygyrvgyoyyyvgvyyvyvgryygvoggyyrygyoryroyyygvgyggovyyvgvvyvygvroyyygggvgvrygrrvrgyogyogvygroyvgy"

def dist_to_next(current_char: str, next_char: str)-> int:
    start_idx = ORDER.index(current_char)
    target_idx = ORDER.index(next_char)
    if start_idx == target_idx:
        return ORDER_LEN
    return (target_idx - start_idx) % ORDER_LEN

def solve(input: str) -> int:
    res = dist_to_next("r", input[0])
    i = 0
    while i+1 < len(input):
        next_idx = i + 1
        res += dist_to_next(input[i], input[next_idx])
        i += 1
    print(res)
    return res



def next_best(current_c: chr, substring: str)->tuple[str, int]:
    dist_list = []
    for c in substring:
        dist = dist_to_next(current_c, c)
        dist_list.append((c, dist))
    return max(dist_list, key=lambda x: x[1])


def sort_string(input: str) -> int:
    temp_substring = input
    res = []
    if len(res) == 0:
            first = next_best("r", temp_substring)
            res.append(first[0])
    temp_substring = temp_substring.replace(first[0], "", 1)
    length = len(temp_substring)
    for _ in range(length):
        next_one = next_best(res[0][0], temp_substring)
        res.append(next_one[0])
        temp_substring = temp_substring.replace(next_one[0], "", 1)
    res_string = "".join(res)
    result = solve(res_string)
    return result





def main():
    #solve(INPUT_STRING)
    sort_string(INPUT_STRING)


if __name__ == "__main__":
    main()




    





