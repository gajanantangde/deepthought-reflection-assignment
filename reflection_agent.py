def reflection_agent():
    print("Daily Reflection Agent")

    locus = input("What affected your day most? (Self/Others/Systems): ")
    orientation = input("Was it related to Past/Present/Future? ")
    radius = input("Impact level? (Immediate/Short-term/Long-term): ")

    print("\nSummary:")
    print(f"Main Source: {locus}")
    print(f"Time Focus: {orientation}")
    print(f"Impact Range: {radius}")
    print("Tomorrow Action: Choose one improvement and execute it.")

reflection_agent()
