def send_reset_email(to_email: str, reset_link: str):
    # In production, replace this with real email sending (SMTP / SendGrid / SES)
    print(f"--- Password reset email to: {to_email} ---")
    print(f"Reset link: {reset_link}")
    print("--- End email ---")
