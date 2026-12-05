\# Leitner



A CLI-based flashcard application built with Python and PostgreSQL, inspired by the Leitner spaced repetition system.



\## About the Project



Leitner helps users learn and memorize information using flashcards organized into six learning slots.



Cards move between slots based on the user's review results and the review schedule.



\## Features



\- User registration and login

\- Create, edit, and delete flashcards

\- Organize flashcards into learning slots

\- Review flashcards using spaced repetition

\- Track cards due for review



\## Technologies



\- Python

\- PostgreSQL

\- psycopg

\- python-dotenv



\## Project Architecture



The project follows a layered architecture:



\- \*\*Domain:\*\* Core entities and business rules

\- \*\*Repositories:\*\* Database operations and data persistence

\- \*\*Services:\*\* Application logic

\- \*\*CLI:\*\* Command-line interface



\## Requirements



\- Python

\- PostgreSQL



\## Installation



1\. Clone the repository:



&#x20;  ```bash

&#x20;  git clone https://github.com/masisalimi/leitner.git

&#x20;  ```



2\. Go to the project directory:



&#x20;  ```bash

&#x20;  cd leitner

&#x20;  ```



3\. Install the required packages:



&#x20;  ```bash

&#x20;  pip install -r requirements.txt

&#x20;  ```



4\. Create a `.env` file based on `.env.example` and enter your PostgreSQL settings.



\## Configuration



The application uses the following environment variables:



\- `DB\_HOST`

\- `DB\_PORT`

\- `DB\_NAME`

\- `DB\_USER`

\- `DB\_PASSWORD`



\## Run the Application



```bash

python main.py

```



\## Project Status



Currently under development.
