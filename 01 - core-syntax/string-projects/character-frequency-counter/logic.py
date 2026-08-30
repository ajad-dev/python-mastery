def character_frequency_counter(raw_string : str) -> dict[str,int]:

    clean_string = "".join([char.lower() for char in raw_string if char.isalpha()])

    frequency = {}
    #
    # for char in clean_string:
    #     score = 0
    #     for target in clean_string:
    #         if char == target:
    #             score += 1
    #         frequency[char] = score
    #
    # return frequency

    # for char in clean_string:
    #
    #     if char not in frequency:
    #         frequency[char] = 1
    #     else:
    #         frequency[char] += 1
    #
    # return frequency

    for char in clean_string:

        frequency[char] = frequency.get(char,0) + 1

    return frequency