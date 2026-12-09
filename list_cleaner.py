names = [ "alice", None, "bob", "charlie", "  "]
cleaned_names =[]

for name in names:
    if name is None or name.strip() =="":
        continue
    cleaned_names.append(name.strip() .upper())

    print("cleaned names:", cleaned_names)
