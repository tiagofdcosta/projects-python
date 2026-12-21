# Object-Oriented Coffee Machine

A command-line coffee vending machine written in Python. It demonstrates object-oriented design by separating menu data, machine resources, and payment handling into independent classes.

## Features

- Serves espresso, latte, and cappuccino
- Checks that sufficient water, milk, and coffee are available
- Accepts multiple coin denominations
- Calculates and returns change
- Tracks machine resources and profit
- Supports machine reports and shutdown commands

## Menu

| Drink | Water | Milk | Coffee | Price |
|---|---:|---:|---:|---:|
| Espresso | 50 ml | 0 ml | 18 g | €1.50 |
| Latte | 200 ml | 150 ml | 24 g | €2.50 |
| Cappuccino | 250 ml | 50 ml | 24 g | €3.00 |

The machine starts with 300 ml of water, 200 ml of milk, and 100 g of coffee.

## Requirements

- Python 3.6 or newer
- No external packages

## Run the Program

From this directory, run:

```bash
python3 coffee_machine.py
```

Then enter a command at the prompt:

```text
What would you like? latte/espresso/cappuccino/
```

Available commands:

- `latte` - order a latte
- `espresso` - order an espresso
- `cappuccino` - order a cappuccino
- `report` - print remaining resources and total profit
- `off` - stop the machine

## Example Session

```text
What would you like? latte/espresso/cappuccino/: latte
Please insert coins.
How many 10 cents?: 0
How many 20 cents?: 0
How many 50 cents?: 0
How many 1€?: 2
How many 2€?: 1
Here is €0.5 in change.
Here is your latte ☕️. Enjoy!
```

The drink is made only after both resource validation and payment validation succeed.

## Project Structure

```text
coffee_machine.py  # Application entry point and command-loop orchestration
menu.py            # Drink and menu models
coffee_maker.py    # Resource inventory and drink preparation
money_machine.py   # Coin processing, payments, change, and profit
```

## Code Explanation

### `coffee_machine.py` - Composition and control flow

The entry point creates one object for each responsibility:

- `Menu` owns the available drinks.
- `CoffeeMaker` owns ingredient quantities.
- `MoneyMachine` owns payment state and profit.

This follows composition: the main module coordinates collaborators but does not implement menu, inventory, or currency rules itself.

The `while is_on` loop repeatedly:

1. Requests a menu item.
2. Normalizes the input with `lower()`.
3. Handles the `off` and `report` commands.
4. Looks up the selected drink.
5. Checks ingredient availability.
6. Processes payment.
7. Deducts ingredients and reports success.

The final `is_on = False` transition gives the loop a clear exit path.

### `menu.py` - Menu domain models

`MenuItem` represents one drink and keeps its name, cost, and ingredient requirements together. Its `ingredients` dictionary gives the other classes a uniform structure to iterate over.

`Menu` owns the configured drink list. `get_items()` produces the slash-separated prompt, while `find_drink()` performs a linear lookup and returns the matching `MenuItem`, or `None` when no drink exists.

### `coffee_maker.py` - Inventory and preparation

`CoffeeMaker.resources` is the machine's authoritative ingredient inventory.

`is_resource_sufficient()` compares every ingredient required by a drink against the matching inventory value. It prints a shortage for each missing ingredient and returns only `True` if the complete drink can be produced.

`make_coffee()` deducts the drink recipe from inventory and confirms completion. Ingredient mutation happens only after the caller has confirmed both resources and payment.

### `money_machine.py` - Payment processing

`MoneyMachine.COIN_VALUES` defines the accepted denominations. `process_coins()` prompts for a quantity of each denomination and accumulates the values into `money_received`.

`make_payment()` verifies the amount against the drink cost:

- If enough money is received, it calculates rounded change, adds the drink cost to profit, resets the inserted-money state, and returns `True`.
- If the amount is insufficient, it resets the inserted-money state and returns `False`.

Separating processing and validation makes the payment result a simple contract: `True` means the machine may prepare the drink.

## Report Example

```text
Water: 300ml
Milk: 200ml
Coffee: 100g
Money: €0
```

Resource reports show remaining inventory. The money report shows cumulative accepted profit, not the coins currently held for a transaction.

## Design Notes

The program is intentionally small and educational, but there are a few areas an experienced implementation would improve:

- Validate unknown menu entries before calling resource and payment methods.
- Separate input parsing and prompting from domain logic.
- Validate numeric coin input and handle `EOFError` or `KeyboardInterrupt`.
- Use a `Decimal` or integer minor-currency units for exact monetary calculations.
- Replace display-only string prompting with more structured menu or data APIs.
- Define a machine state or service class instead of keeping loop state in the entry module.
- Add unit tests for ingredient shortages, exact payment, insufficient payment, change, and refund behavior.

These changes would preserve the current responsibilities while making the program safer and easier to extend.
