Office_location = ["kathmandu", 44600]
print("City:", Office_location[0])
print("Postal Code:", Office_location[1])


Office_location[0] = "pokhara"  # This will raise an error because tuples are immutable

print("Updated City:", Office_location[0])