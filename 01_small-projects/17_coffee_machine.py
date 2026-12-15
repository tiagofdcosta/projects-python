"""
1. Perguntar ao utilizador o que quer.
2. Procurar essa bebida no menu.
3. Verificar se existem ingredientes.
4. Pedir dinheiro.
5. Verificar se o pagamento é suficiente.
6. Gastar os ingredientes.
7. Entregar a bebida.


FUNCIONS:
Verificar ingredientes  -> is_resource_sufficient()
Receber dinheiro        -> process_coins()
Verificar pagamento    -> is_transaction_successful()
Preparar café          -> make_coffee()


INÍCIO
Escolher bebida
Se bebida não existe:
    continuar
Se bebida não existe em stock:
    mostrar erro
    continuar
Receber moedas
Calcular total
Se total < preço:
    devolver dinheiro
    continuar
Calcular troco
Diminuir recursos
Aumentar lucro
Preparar bebida
Voltar ao início
FIM
"""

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



profit = 0                                                                          # Machine without money

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}


def is_ressource_sufficient(order_ingredients):
    """Return True when order can be mande, False if ingredients are insuficient"""
    is_enough = True
    for item in order_ingredients:
        if order_ingredients[item] >= resources[item]:
            print(f"Is not enought {item}")
            is_enough = False
    return is_enough


def process_coins():
    """Returns the calculated coins inserted"""
    print("Please insert coins")
    total = int(input("How many 10 cents?: ")) * 0.10
    total += int(input("How many 20 cents?: ")) * 0.20
    total += int(input("How many 50 cents?: ")) * 0.50
    total += int(input("How many 1€?: ")) * 1
    total += int(input("How many 2€?: ")) * 2
    return total


def is_transaction_successful(money_received, drink_cost):
    "Return True when the payment is accepted or False if money is insuffucient"
    if money_received >= drink_cost:
        change = round(money_received - drink_cost, 2)                          # 2 decimals
        print(f"Here is €{change:.2} in change")
        global profit                                                           # Globarl Variable
        profit += drink_cost
        return True
    else: 
        print(f"Sorry, not enough money. Money refunded")
        return False


def make_coffee(drink_name, order_igredients):
    """Deduct the required ingredients from the resources"""
    for item in order_igredients:
        resources[item] -= order_igredients[item]
    print(f"Here is your {drink_name}")


is_on = True

while is_on:
    choice = input("What would you like? (espresso/latte/cappuccino/): ").lower()
    if choice == "off":                                                            # Turn off the machine
        is_on = False
    elif choice == "report":
        print(f"Water: {resources["water"]}ml")
        print(f"Milk: {resources["milk"]}ml")
        print(f"Coffee: {resources["coffee"]}ml")
        print(f"Money: €{profit}") 
    else:
        drink = MENU[choice]
        if is_ressource_sufficient(drink["ingredients"]):
            payment = process_coins()
            if is_transaction_successful(payment, drink["cost"]):
                make_coffee(choice, drink["ingredients"])
