import re

def email_sender(text):
    match = re.search(r"From:.*<(.+?)>", text)
    return match.group(1) if match else None

def email_recipient(text):
    match = re.search(r"To:.*<(.+?)>", text)
    return match.group(1) if match else None

def email_subject(text):
    match = re.search(r"Subject:\s*(.+)", text)
    return match.group(1) if match else None

def email_body(text):
    match = re.search(r"\n\n(.*)", text, re.DOTALL)
    return match.group(1).strip() if match else None



with open('email.txt', 'r') as file:
    content = file.read()

print("Sender:", email_sender(content))
print("Recipient:", email_recipient(content))
print("Subject:", email_subject(content))
print("Body:\n" + email_body(content))