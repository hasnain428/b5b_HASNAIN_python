usernames = ["bob", "alice", "sam", "jennifer", "max"]
long_usernames = list(filter(lambda name: len(name) >= 6, usernames))
print(long_usernames)