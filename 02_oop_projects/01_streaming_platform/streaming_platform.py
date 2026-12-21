class Customer:
    def __init__(self, name, email, plan):
        """Initialize a customer and validate the selected subscription plan."""
        self.name = name
        self.email = email
        self.available_plans = ["Basic", "Premium"]
        if plan in self.available_plans:
            self.plan = plan
        else:
            print("Invalid plan")

    def change_plan(self, new_plan):
        """Change the customer's plan if it is included in the valid plans."""
        if new_plan in self.available_plans:
            self.plan = new_plan
            print(f"Plan changed successfully to {self.plan}")
            return True
        else:
            print("Invalid plan")
            return False

    def watch_movie(self, movie, movie_plan):
        """Check whether the customer's plan allows access to the movie."""
        if self.plan == movie_plan:
            print(f"Movie {movie} watched successfully")
        elif self.plan == "Premium":
            print(f"Movie {movie} watched successfully")
        elif self.plan == "Basic" and movie_plan == "Premium":
            print(f"Upgrade to Premium to watch the movie {movie}")
        else:
            print("Invalid plan")


customer = Customer("Tiago", "tiago@email.com", "Premium")
print(customer.change_plan("Basic"))

customer.watch_movie("Matrix", "Premium")
print(customer.change_plan("Premium"))
customer.watch_movie("Matrix", "Premium")
