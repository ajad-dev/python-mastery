vault: list[dict[str, str | dict[str, str]]] = [
    {
        "question": "What is the capital of France?",
        "options": {"A": "London", "B": "Paris", "C": "Berlin"},
        "answer": "B"
    },
    {
        "question": "Which programming language is known for web development?",
        "options": {"A": "HTML", "B": "Python", "C": "SQL"},
        "answer": "A"
    },
    {
        "question": "What is the largest planet in our solar system?",
        "options": {"A": "Earth", "B": "Jupiter", "C": "Mars"},
        "answer": "B"
    },
    {
        "question": "Who wrote the novel 'Harry Potter'?",
        "options": {"A": "J.K. Rowling", "B": "George Orwell", "C": "Mark Twain"},
        "answer": "A"
    },
    {
        "question": "What does CPU stand for?",
        "options": {
            "A": "Central Processing Unit",
            "B": "Computer Personal Unit",
            "C": "Central Program Utility"
        },
        "answer": "A"
    },
    {
        "question": "Which data structure uses FIFO order?",
        "options": {"A": "Stack", "B": "Queue", "C": "Tree"},
        "answer": "B"
    },
    {
        "question": "What is the boiling point of water at sea level?",
        "options": {"A": "50°C", "B": "100°C", "C": "150°C"},
        "answer": "B"
    },
    {
        "question": "Which company created the Python programming language?",
        "options": {
            "A": "Microsoft",
            "B": "Apple",
            "C": "Python was created by Guido van Rossum"
        },
        "answer": "C"
    },
    {
        "question": "What is the smallest prime number?",
        "options": {"A": "0", "B": "1", "C": "2"},
        "answer": "C"
    },
    {
        "question": "Which protocol is used for secure websites?",
        "options": {"A": "HTTP", "B": "HTTPS", "C": "FTP"},
        "answer": "B"
    }
]

def fetcher():
    return vault

def grader(user_choice : str, correct_answer : str):

    return user_choice == correct_answer
