raw_user_ids = {101, 102, 103, 101, 104, 102, 105}
print(raw_user_ids)

raw_user_ids.add(105)
if 105 in raw_user_ids:
    print("User 105 is registered.")
