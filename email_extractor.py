import re

# Open and read the input file
with open("input.txt", "r") as file:
    text = file.read()

# Regular expression to find email addresses
pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

emails = re.findall(pattern, text)

print("=" * 40)
print("EXTRACTED EMAIL ADDRESSES")
print("=" * 40)

for email in emails:
    print(email)

# Save emails to a text file
with open("extracted_emails.txt", "w") as file:
    for email in emails:
        file.write(email + "\n")

print("\nEmail addresses have been saved to 'extracted_emails.txt'")