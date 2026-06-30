# Spam Email Detection

email = input("Enter Email Message: ")

if "win" in email.lower() or "prize" in email.lower() or "free" in email.lower() or "offer" in email.lower():
    print("\nSpam Email")
    print("Suggestion: Delete the email or mark it as Spam.")
else:
    print("\nNot a Spam Email")
    print("Suggestion: Safe to read.")