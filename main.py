# Michael Sena
# November 30, 2026
# CECS 277 - Lab 11 - Factory Method
# Program that cleans and validates customer information.

import check_input
from field import FieldProcessor

def load_records(filename):
    """Read customer information into a two-dimensional list."""

    records = []

    # Open the customer file for reading
    with open(filename, "r") as file:

        # Read one customer at a time
        for line in file:

            # Remove surrounding whitespace and split at commas
            record = line.strip().split(",")

            # Add the customer to the list of records
            records.append(record)

    return records


def save_records(filename, records):
    """Write the updated customer records to a file."""

    # Open the file for writing
    with open(filename, "w") as file:

        for record in records:

            # Combine customer fields with commas
            file.write(",".join(record) + "\n")


def main():
    """Allow the user to validate, display, and save customer records."""

    print("- Customer Data Validator -")

    # Load all customer records
    records = load_records("customers.txt")

    print(f"Loaded {len(records)} records from 'customers.txt'")

    # Continue displaying the menu until the user quits
    while True:

        print("\n1. Validate Email Addresses")
        print("2. Validate Phone Numbers")
        print("3. Display Records")
        print("4. Save and Quit")

        choice = check_input.get_int_range("Enter choice: ", 1, 4)

        if choice == 1 or choice == 2:

            # Create one processor for all customer records
            processor = FieldProcessor()

            # Process each customer in the list
            for i in range(len(records)):

                valid, records[i] = processor.process_record(
                    choice, records[i]
                )

                # Keep asking for corrections until the field is valid
                while not valid:

                    if choice == 1:
                        print(f"Invalid Email Found: {records[i][choice]}")

                        records[i][choice] = input(
                            "Please enter valid email: "
                        )

                    else:
                        print(f"Invalid Phone Number Found: {records[i][choice]}")

                        records[i][choice] = input(
                            "Please enter valid phone number: "
                        )

                    # Clean and validate the corrected information
                    valid, records[i] = processor.process_record(
                        choice, records[i]
                    )

            print("All records checked.")

        elif choice == 3:

            # Display the column headings
            print(f"{'Name:':<18}{'Email:':<30}{'Phone:'}")

            # Display each customer's information
            for record in records:
                print(f"{record[0]:<18}{record[1]:<30}{record[2]}")

        else:

            # Save the updated records and exit the menu
            print("Saving updated_customers.txt")
            save_records("updated_customers.txt", records)
            break

main()