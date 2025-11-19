import sys

if len(sys.argv) != 5:
    print("Usage: python booking.py <hotel_name> <days> <room_type> <guests>")
    print("Using default values...\n")

    hotel_name = "Ram residency"
    days = 5
    room_type = "Deluxe"
    guests = 3

else:
    hotel_name = sys.argv[1]
    days = sys.argv[2]
    room_type = sys.argv[3]
    guests = sys.argv[4]

print("\n--- Booking Summary ---")
print(f"Hotel Name     : {hotel_name}")
print(f"Number of Days : {days}")
print(f"Room Type      : {room_type}")
print(f"Guests         : {guests}")
print("------------------------\n")
