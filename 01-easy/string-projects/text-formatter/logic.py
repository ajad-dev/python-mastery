def format_text(text : str, style : int, number : int | None = None) -> str | None:

    if style == 1:
        return text.upper()

    elif style == 2:
        return text.lower()

    elif style == 3:
        return text.title()

    elif style == 4:

        text_list: list[str] = text.split()
        string: str = "_".join(text_list)

        return string.lower()


    elif style == 5:

        text = text.lower()
        string = ""
        for idx, char in enumerate(text, start=1):
            if number:
                if idx % number == 0:
                    string += char.upper()
                else:
                    string += char

        return string


    elif style == 6:

        text = text.upper()
        string = ""
        for idx, char in enumerate(text, start=1):
            if number:
                if idx % number == 0:
                    string += char.lower()
                else:
                    string += char

        return string
