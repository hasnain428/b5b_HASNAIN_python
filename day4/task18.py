def process_task():
    status = "pending"

    def complete_task():
        nonlocal status
        status = "completed"

    print(f"--- Task 4 ---\nStatus before: {status}")
    complete_task()
    print(f"Final status: {status}\n")

process_task()


