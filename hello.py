from datetime import datetime

def show_menu():
    print("\n=== AI Learning Tracker ===")
    print("1. Add a learning topic")
    print("2. View learning topics")
    print("3. Exit")


def add_topic(topics):
    topic = input("Enter the topic you learned: ").strip()

    if not topic:
        print("Topic cannot be empty.")
        return

    topics.append({
        "topic": topic,
        "date": datetime.now().strftime("%Y-%m-%d")
    })

    print("Topic added successfully!")


def view_topics(topics):
    if not topics:
        print("\nNo learning topics added yet.")
        return

    print("\n=== Your Learning Topics ===")

    for number, item in enumerate(topics, start=1):
        print(f"{number}. {item['topic']} - {item['date']}")


def main():
    topics = []

    print("Welcome to the AI Learning Tracker!")

    while True:
        show_menu()

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            add_topic(topics)
        elif choice == "2":
            view_topics(topics)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
