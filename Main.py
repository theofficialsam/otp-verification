import random


def generate_otp():
    """Generate a random 4-digit OTP."""
    return random.randint(1000, 9999)


def validate_otp(otp):
    """Validate the OTP entered by the user."""
    while True:
        check = input("\nPlease enter the 4-digit OTP generated above: 🔐 ")

        try:
            check = int(check)
        except ValueError:
            print("Invalid input! 🙅🏻")
            continue

        if check != otp:
            print("Access denied! 🔒")
        else:
            print("Access granted! 🔓")
            break


otp = generate_otp()

print("Your 4-digit OTP is: 🔑", otp)

validate_otp(otp)