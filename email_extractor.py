import re

print("=" * 50)
print("EMAIL EXTRACTOR AUTOMATION SCRIPT")
print("=" * 50)

try:
    # Read input file
    with open("input.txt", "r", encoding="utf-8") as file:
        content = file.read()

    # Extract email addresses using Regex
    emails = re.findall(
        r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
        content
    )

    # Remove duplicates while preserving order
    emails = list(dict.fromkeys(emails))

    # Save extracted emails
    with open("extracted_emails.txt", "w", encoding="utf-8") as file:
        file.write("EXTRACTED EMAIL ADDRESSES\n")
        file.write("=" * 30 + "\n\n")

        for email in emails:
            file.write(email + "\n")

    print("\nEmail Extraction Completed Successfully!")
    print(f"Total Unique Emails Found: {len(emails)}")

    print("\nExtracted Emails:")
    print("-" * 30)

    for email in emails:
        print(email)

    print("\nResults saved in 'extracted_emails.txt'")

except FileNotFoundError:
    print("\nError: input.txt file not found.")
    print("Make sure input.txt is in the same folder as email_extractor.py")

except Exception as e:
    print(f"\nAn error occurred: {e}")