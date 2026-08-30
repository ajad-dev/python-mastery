
db: dict[str, tuple[tuple[str], str]] = {
    # question : ((a, b, c), b)
}

def add_question(
        prompt: str,
        options: tuple,
        answer: str
        ) -> bool:

    if prompt in db:
        return False

    if answer not in options:
        return False

    db[prompt] = (options, answer)
    return True

def get_all_prompts() -> list[str]:

    return [question for question in db]

def get_question_data(prompt: str) -> tuple | None:

    if prompt not in db:
        return None

    return db[prompt]
