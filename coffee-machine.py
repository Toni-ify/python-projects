MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

water = 300
milk = 200
coffee = 100
money = 0

def get_report():
    print(f"Water: {water}ml\nMilk: {milk}ml\nCoffee: {coffee}g\nMoney: ${money}")

def process_coin():
    print('Please insert coins.')

    quarters = int(input('How many quarters?: '))
    dimes = int(input('How many dimes?: '))
    nickels = int(input('How many nickels?: '))
    pennies = int(input('How many pennies?: '))
    money = (quarters * 0.25) + (dimes * 0.10) + (nickels * 0.05) + (pennies * 0.01)

    return money

def get_ingrediensts(request):
    ingredients = MENU[request]['ingredients']
    return ingredients

def get_cost(request):
     cost = MENU[request]['cost']
     return cost

def check_resources_sufficient(request):
    ingredients = get_ingrediensts(request)
    resource = ''
    for i in ingredients:
        if i == 'water' and water < ingredients[i]:
            resource = i
        elif i == 'milk' and milk < ingredients[i]:
            resource = i
        elif i == 'coffee' and coffee < ingredients[i]:
            resource = i
    if resource == '':
        return True
    else:
        print(f"Sorry there is not enough {resource}.")
        return False
    
def check_transaction_successful(request):
    coins = process_coin()
    cost = get_cost(request)
    if coins < cost:
        print(f"Sorry that's not enough money. Money refunded.")
    else: 
        global money
        money += cost
        change = coins - cost
        print(f"Here is ${change} in change.")
        print(f"Here is your {request} 🍵 Enjoy!")

def make_coffee(request):
    ingredients = get_ingrediensts(request)
    print(ingredients)
    i_water = 0
    i_milk = 0
    i_coffee = 0

    for ingredient in ingredients:
        if ingredient == 'water':
            i_water += ingredients[ingredient]
        elif ingredient == 'milk':
            i_milk += ingredients[ingredient]
        elif ingredient == 'coffee':
            i_coffee += ingredients[ingredient]

    global water
    global milk
    global coffee

    water -= i_water
    milk -= i_milk
    coffee -= i_coffee


is_continue = True

while is_continue:
    request = input("What would you like? (espresso/latte/cappuccino): ")

    if request == 'report':
        get_report()
       
    else:
        if request == 'latte':
            resource = check_resources_sufficient(request)
            if resource == True:
                check_transaction_successful(request)
                make_coffee(request)
        elif request == 'cappuccino':
            resource = check_resources_sufficient(request)
            if resource == True:
                check_transaction_successful(request)
                make_coffee(request)
        elif request == 'espresso':
            resource = check_resources_sufficient(request)
            if resource == True:
                check_transaction_successful(request)
                make_coffee(request)
        else: 
            is_continue = False









      

