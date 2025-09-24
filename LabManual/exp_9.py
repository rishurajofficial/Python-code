# Declare a tuple with 5 sport names
sports = ("Cricket", "Football", "Tennis", "Basketball", "Golf")

# Declare a tuple with 5 player names
players = ("Virat Kohli", "Lionel Messi", "Serena Williams", "LeBron James", "Tiger Woods")

# Print the header
print("Sports and their Players:")

# Use a for loop with zip() to iterate through both tuples at once
for sport, player in zip(sports, players):
    print(f"{sport}: {player}")
