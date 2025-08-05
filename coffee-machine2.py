# ☕ Coffee Machine Menu with ingredients and cost
MENU = {
    "espresso": {
        "ingredients": {"water": 50, "coffee": 18},
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {"water": 200, "milk": 150, "coffee": 24},
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {"water": 250, "milk": 100, "coffee": 24},
        "cost": 3.0,
    }
}

# 🔧 Initial resource levels
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "money": 0
}

def print_report():
    """🧾 Display current resource levels."""
    print(f"Water: {resources['water']}ml")
    print(f"Milk: {resources['milk']}ml")
    print(f"Coffee: {resources['coffee']}g")
    print(f"Money: ${resources['money']}")

def process_coins():
    """💰 Ask user to insert coins and return total amount."""
    print("Please insert coins.")
    quarters = int(input("How many quarters?: "))   # $0.25
    dimes = int(input("How many dimes?: "))         # $0.10
    nickels = int(input("How many nickels?: "))     # $0.05
    pennies = int(input("How many pennies?: "))     # $0.01
    total = quarters * 0.25 + dimes * 0.10 + nickels * 0.05 + pennies * 0.01
    return total

def has_sufficient_resources(drink):
    """✅ Check if there are enough resources to make the drink."""
    for item, amount_needed in MENU[drink]["ingredients"].items():
        if resources.get(item, 0) < amount_needed:
            print(f"Sorry, there is not enough {item}.")
            return False
    return True

def make_coffee(drink):
    """🔧 Deduct ingredients from resources to make the drink."""
    for item, amount in MENU[drink]["ingredients"].items():
        resources[item] -= amount

def handle_transaction(drink, payment):
    """💳 Process payment and update money if successful."""
    cost = MENU[drink]["cost"]
    if payment < cost:
        print("Sorry, that's not enough money. Money refunded.")
        return False
    change = round(payment - cost, 2)
    if change > 0:
        print(f"Here is ${change} in change.")
    resources["money"] += cost
    print(f"Here is your {drink} ☕ Enjoy!")
    return True

# 🚀 Main loop
def coffee_machine():
    while True:
        choice = input("What would you like? (espresso/latte/cappuccino): ").lower()

        if choice == "report":
            print_report()
        elif choice in MENU:
            if has_sufficient_resources(choice):
                payment = process_coins()
                if handle_transaction(choice, payment):
                    make_coffee(choice)
        else:
            print("Turning off the machine. Goodbye!")
            break

# 🔁 Start the coffee machine
coffee_machine()