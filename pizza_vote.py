pizzas_list = []

while True:
    pizza = input("Ваша піца (Enter, щоб закінчити): ").strip().lower()

    if len(pizza)==0:
        break

    pizzas_list.append(pizza)

votes = {}

for pizza in pizzas_list:
    if pizza in votes:
        votes[pizza] += 1
    else:
        votes[pizza] = 1

if len(votes) == 0:
    print("Голосів немає")
else:
    for pizza in votes:
        print(pizza.capitalize(), "-", votes[pizza])

    winner_pizza = ""
    winner_votes = 0
    for pizza in votes:
        if votes[pizza] > winner_votes:
            winner_votes = votes[pizza]
            winner_pizza = pizza

    print(f"Перемогла «{winner_pizza.capitalize()}», голосів: {winner_votes}")