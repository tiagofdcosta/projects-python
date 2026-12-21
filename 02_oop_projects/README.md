# Streaming Platform

A simple Python object-oriented example representing customers of a streaming platform.

The program creates customers with a name, email, and subscription plan. It supports plan changes and checks whether a customer can watch a movie.

## Code structure

- `Customer`: represents a platform customer.
- `__init__(name, email, plan)`: initializes the customer data.
- `available_plans`: contains the valid plans: `Basic` and `Premium`.
- `plan`: stores the customer's current plan.
- `change_plan(new_plan)`: changes the plan and returns `True`; returns `False` for an invalid plan.
- `watch_movie(movie, movie_plan)`: checks whether the customer can watch the selected movie.

## Access rules

- A customer can watch a movie included in their current plan.
- Premium customers can watch Basic and Premium movies.
- Basic customers cannot watch Premium movies and are prompted to upgrade.
- Any plan other than `Basic` or `Premium` is invalid.

## Run

From the project directory, run:

```bash
python 01_streaming_platform.py
```

## Example flow

The script creates a customer with the `Premium` plan, changes it to `Basic`, attempts to watch `Matrix`, and then switches back to `Premium`.
