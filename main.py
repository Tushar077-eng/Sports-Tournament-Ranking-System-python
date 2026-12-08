
# ==========================================
# SPORTS TOURNAMENT RANKING SYSTEM
# Developed by: Tushar Kumar
# Roll No: 25EACCA110
# ==========================================

teams = []

# Calculate team points
def calculate_points(team):
    team["played"] = team["wins"] + team["draws"] + team["losses"]
    team["points"] = (team["wins"] * 3) + team["draws"]


# Compare two teams
def is_better(a, b):
    if a["points"] != b["points"]:
        return a["points"] > b["points"]

    if a["wins"] != b["wins"]:
        return a["wins"] > b["wins"]

    return a["goal_difference"] > b["goal_difference"]


# Add a new team
def add_team():
    name = input("\nEnter team name: ").strip()

    if not name:
        print("Team name cannot be empty!")
        return

    if any(t["name"].lower() == name.lower() for t in teams):
        print("Team already exists!")
        return

    try:
        wins = int(input("Enter number of wins: "))
        draws = int(input("Enter number of draws: "))
        losses = int(input("Enter number of losses: "))
        goal_difference = int(input("Enter goal difference: "))

        if min(wins, draws, losses) < 0:
            print("Statistics cannot be negative!")
            return

        team = {
            "name": name,
            "wins": wins,
            "draws": draws,
            "losses": losses,
            "played": 0,
            "points": 0,
            "goal_difference": goal_difference
        }

        calculate_points(team)
        teams.append(team)

        print("\nTeam added successfully!")

    except ValueError:
        print("Invalid input! Please enter numbers.")


# Display tournament rankings
def display_teams():
    if not teams:
        print("\nNo teams available!")
        return

    print("\n" + "=" * 85)
    print("                 SPORTS TOURNAMENT RANKING")
    print("=" * 85)

    print(f"{'Rank':<6}{'Team':<20}{'Played':<10}"
          f"{'Wins':<8}{'Draws':<8}{'Losses':<9}{'Points':<8}")

    print("-" * 85)

    for i, team in enumerate(teams, start=1):
        print(f"{i:<6}{team['name']:<20}{team['played']:<10}"
              f"{team['wins']:<8}{team['draws']:<8}"
              f"{team['losses']:<9}{team['points']:<8}")

    print("=" * 85)


# ==========================================
# HEAP SORT
# ==========================================

def heapify(arr, size, root):
    largest = root
    left = 2 * root + 1
    right = 2 * root + 2

    if left < size and is_better(arr[left], arr[largest]):
        largest = left

    if right < size and is_better(arr[right], arr[largest]):
        largest = right

    if largest != root:
        arr[root], arr[largest] = arr[largest], arr[root]
        heapify(arr, size, largest)


def heap_sort(arr):
    n = len(arr)

    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # Extract elements
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)

    # Reverse for highest ranking first
    arr.reverse()


# ==========================================
# QUICK SORT
# ==========================================

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if is_better(arr[j], pivot):
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)

        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)


# ==========================================
# MAIN MENU
# ==========================================

def main():
    while True:
        print("\n")
        print("=" * 45)
        print("       SPORTS TOURNAMENT SYSTEM")
        print("=" * 45)
        print("1. Add Team")
        print("2. Display Teams")
        print("3. Sort Using Heap Sort")
        print("4. Sort Using Quick Sort")
        print("5. Exit")
        print("=" * 45)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_team()

        elif choice == "2":
            display_teams()

        elif choice == "3":
            if not teams:
                print("\nNo teams to sort!")
            else:
                heap_sort(teams)
                print("\nRanking sorted successfully using Heap Sort!")
                display_teams()

        elif choice == "4":
            if not teams:
                print("\nNo teams to sort!")
            else:
                quick_sort(teams, 0, len(teams) - 1)
                print("\nRanking sorted successfully using Quick Sort!")
                display_teams()

        elif choice == "5":
            print("\nThank you for using Sports Tournament Ranking System!")
            print("Developed by Tushar Kumar")
            break

        else:
            print("\nInvalid choice! Please try again.")


if __name__ == "__main__":
    main()
