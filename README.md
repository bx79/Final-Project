# Sphynx

A fun entertainment site where players can answer trivia and riddle questions. Players can also write their own custom questions for others to play!

**Live site:** [final-project-five-silk.vercel.app](https://final-project-five-silk.vercel.app/)

**Author:** Betty Au

*Built for CMSC388J.*

---

## Features

- Registration, login, and logout
- Choose between **trivia** and **riddle** questions
- Account page with stats on how well you're answering questions
- Write custom trivia or riddle questions for other players (login required)
- Questions pulled from external Trivia and Riddles APIs

## Registration and Login

- Users can register, log in, and log out.
- Registered users can access an account page showing their answering stats.
- From the account page, users can write custom questions. Users who are not logged in cannot access this page.

## Forms

| Form | Description |
| --- | --- |
| Registration | Users enter their information to sign up for an account |
| Login | Users enter their information to get back into an account |
| Submit an answer | User gives a string answer to a trivia question or riddle |
| Write your own question | User submits a custom trivia or riddle question along with its answer |

## Blueprints and Routes

### Users

| Route | Purpose |
| --- | --- |
| `/register` | Create an account |
| `/login` | Log in |
| `/logout` | Log out |
| `/account` | View answering stats and write custom questions |

### Questions

| Route | Purpose |
| --- | --- |
| `/home` | Players select the type of question they want to answer |
| `/sphynx` | Displays the question and the answer form |
| `/results` | Shows the result of the submitted answer |
| `/write_custom` | Write a custom question |

## Database

### Users

| Field | Description |
| --- | --- |
| Username | The user's chosen username |
| Password | The user's password (hashed) |
| Email | The user's email address |
| Questions answered | Total number of questions answered |
| Questions correctly answered | Number of questions answered correctly |

### Questions

Used specifically for custom questions.

| Field | Description |
| --- | --- |
| Question | The question text |
| Answer | The correct answer |
| Question type | `true` = trivia, `false` = riddle. Used to filter trivia vs. riddle questions when prompting players |

## APIs

- **Trivia API:** retrieves questions from a database of trivia questions
- **Riddles API:** retrieves questions from a database of riddles
