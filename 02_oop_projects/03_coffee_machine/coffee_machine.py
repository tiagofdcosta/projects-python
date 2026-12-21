from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

money_machine = MoneyMachine()                      # Variable = Object     Class = MoneyMachine
coffee_maker = CoffeeMaker()                        # Class = CoffeeMaker
menu = Menu()
is_on = True

                            

while is_on:
    options = menu.get_items()                                  # Class = Menu      Object = menu      Method = get.items
    choice = input(f"What would you like? {options}").lower()
    if choice == "off":
        is_on = False
    elif choice == "report":
        coffee_maker.report()                                   # object.method()
        money_machine.report()   
    else:
        drink = menu.find_drink(choice)
        if coffee_maker.is_resource_sufficient(drink):
            if money_machine.make_payment(drink.cost):
                coffee_maker.make_coffee(drink)
        
