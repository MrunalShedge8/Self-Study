def book_movie_tickets():
    try:
        # 1. Accept details from the user
        customer_name = input("Enter Customer Name: ").strip()
        if not customer_name:
            raise ValueError("Customer name cannot be empty.")

        num_tickets = int(input("Enter Number of Tickets: "))
        if num_tickets <= 0:
            raise ValueError("Number of tickets must be greater than 0.")

        ticket_price = float(input("Enter Ticket Price: "))
        if ticket_price <= 0:
            raise ValueError("Ticket price must be greater than 0.")

        # 2. Calculate and display the total ticket cost
        total_cost = num_tickets * ticket_price

        print("\n--- Booking Confirmation ---")
        print(f"Customer Name     : {customer_name}")
        print(f"Number of Tickets : {num_tickets}")
        print(f"Ticket Price      : {ticket_price:.2f}")
        print(f"Total Cost        : {total_cost:.2f}")

    # 3. Handle invalid input types (e.g., entering letters for numbers)
    except ValueError as err:
        print(f"\nInput Error: {err}")
    except Exception as err:
        print(f"\nAn unexpected error occurred: {err}")

if __name__ == "__main__":
    book_movie_tickets()