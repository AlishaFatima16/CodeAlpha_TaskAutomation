import re
import os


def extract_emails_from_file(input_file):
    if not os.path.exists(input_file):
        print(f"Error: File '{input_file}' not found.")
        return []

    email_pattern = r'[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}'

    with open(input_file, "r") as f:
        content = f.read()

    emails = re.findall(email_pattern, content)

    unique_emails = list(dict.fromkeys(emails))

    return unique_emails


def save_emails_to_file(emails, output_file):
    with open(output_file, "w") as f:
        for email in emails:
            f.write(email + "\n")
    print(f"Emails saved to '{output_file}'")


def main():
    print("=== EMAIL EXTRACTOR ===\n")

    input_file = input("Enter the input text file name (e.g. sample_emails.txt): ").strip()

    print(f"\nScanning '{input_file}' for email addresses...")

    emails = extract_emails_from_file(input_file)

    if not emails:
        print("No email addresses found.")
        return

    print(f"\nFound {len(emails)} unique email(s):\n")
    for i, email in enumerate(emails, 1):
        print(f"  {i}. {email}")

    output_file = "extracted_emails.txt"
    save_emails_to_file(emails, output_file)

    print("\nDone!")


if __name__ == "__main__":
    main()