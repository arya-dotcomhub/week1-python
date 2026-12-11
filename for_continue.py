names = [ "alice", None, "bob", "chalrie", " "]
clean_names = []
for names in names:
    if names is None or names.strip() == "":
        continue
    clean_names.append(names.strip().upper())
    print("Cleaned names:", clean_names)
