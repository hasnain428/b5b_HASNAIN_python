call_count = 0

def track_calls():
    global call_count
    call_count += 1
    print(f"track_calls() has been called {call_count} time(s)")

print("--- Task 1 ---")
track_calls()
track_calls()
track_calls()
track_calls()
print(f"Final count: {call_count}\n")
