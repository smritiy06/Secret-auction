print("Welcome to secret auction program.")
bidders = {}
countinue_bidding = True
while countinue_bidding:
    name = input("What's your name?: ")
    bid = int(input("What's your bid?: $"))
    bidders[name]=bid

    more = input("Are there any other bidders? Type 'yes or 'no'.\n").lower()

    if more == "yes":
        print("\n"*100)
    else:
        key1 = max(bidders, key=bidders.get)
        value = max(bidders.values())
        print(f"The winner is {key1} with a bid of ${value}")
        countinue_bidding = False
