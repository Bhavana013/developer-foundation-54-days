# Problem 3: Keep unique tags and check whether a tag is present.
tags = {"python", "beginner", "python"}
tags.add("practice")
print("Unique tags:", sorted(tags))
print("Has Python tag:", "python" in tags)