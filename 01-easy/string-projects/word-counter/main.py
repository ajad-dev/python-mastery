import logic

while True:

    text = input("Enter text to analyze (or 'q' to quit) : ")

    if text == "q":
        break

    if not text.strip():
        print("text must type something.")
        continue

    result = logic.analyze_text(text)

    print(f"Words: {result['total words']} | Unique Words: {result['total unique words']} | Chars (Total): {result['total characters with spaces']} | Chars (No Spaces): {result['total characters without spaces']}")