# True or False Quiz

This Python command-line program presents true or false questions, validates the answers, and displays the final score.

## How to Run

Python 3 is required. No external libraries are used.

```bash
cd 04_quiz_game
python3 main_quizz.py
```

Answer each question with `True` or `False`. The comparison is case-insensitive.

## How It Works

The program follows these steps:

1. `data.py` provides the list of questions and answers.
2. `main_quizz.py` converts each entry into a `Question` object.
3. `QuizBrain` receives the list of questions and controls the quiz flow.
4. Each cycle displays a question and receives the user's answer.
5. `check_answer()` compares the answer with the correct answer and updates the score.
6. When no questions remain, the program displays the final result.

```text
question_data
    ↓
Question objects
    ↓
QuizBrain
    ↓
question → answer → score
    ↓
final result
```

## Project Structure

- `main_quizz.py`: entry point; creates the objects and starts the quiz loop.
- `question_model.py`: defines the `Question` class, which stores the text and answer.
- `quiz_brain.py`: controls the questions, checks answers, and maintains the score.
- `data.py`: contains the question data.

## Main Classes

### `Question`

Represents an individual question. Stores `text` and `answer` as separate attributes.

### `QuizBrain`

Stores the question list, the current question number, and the score. Its main methods are:

- `still_has_questions()`: checks whether any questions remain.
- `next_question()`: displays the next question and receives the answer.
- `check_answer()`: validates the answer and updates the score.
