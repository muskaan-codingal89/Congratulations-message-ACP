
# Our starting string (with accidental extra spaces at the beginning and end)
user_input = "   Welcome to Python Programming!   "

print("--- Original String ---")
print(f"'{user_input}'\n")

print("--- Executing String Operations ---")

# 1. Stripping Whitespace: Removes leading and trailing spaces
clean_text = user_input.strip()
print(f"1. stripped:     '{clean_text}'")

# 2. Case Conversion: Making it loud, quiet, or formatted like a title
print(f"2. upper():      {clean_text.upper()}")
print(f"2. lower():      {clean_text.lower()}")

# 3. Slicing: Extracting a specific part of the string using indices [start:stop]
# This grabs characters from index 11 up to (but not including) 17
substring = clean_text[11:17]
print(f"3. sliced [11:17]: {substring} (extracted 'Python')")

# 4. Replacing: Swapping out a specific word or character for another
modified_text = clean_text.replace("Programming", "Development")
print(f"4. replace():    {modified_text}")

# 5. Splitting: Breaking the string apart wherever there is a space, turning it into a list
words_list = clean_text.split(" ")
print(f"5. split():      {words_list}")

# 6. Membership Checking: Verifying if a specific substring exists inside the text
has_python = "Python" in clean_text
print(f"6. 'in' check:   Does it contain 'Python'? {has_python}")