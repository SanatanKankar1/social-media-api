# Social Media API

A REST API where users sign up, log in, write posts, search them and vote on them. Built with FastAPI, PostgreSQL, SQLAlchemy and Alembic.

I built this while learning from freeCodeCamp's Python API development course.

## What it does

| Request | What happens | Login needed |
|---|---|---|
| `POST /users/` | Sign up. The password is stored only as a bcrypt hash | No |
| `GET /users/{id}` | See a user | No |
| `POST /login` | Log in and get a JWT token | No |
| `GET /posts/` | List posts with their votes, using `search`, `limit` and `skip` | No |
| `GET /posts/{id}` | See one post | No |
| `POST /posts/` | Write a post | Yes |
| `PUT /posts/{id}` | Update a post, only if it is yours | Yes |
| `DELETE /posts/{id}` | Delete a post, only if it is yours | Yes |
| `POST /vote/` | Vote (`dir` = 1) or take the vote back (`dir` = 0) | Yes |

## The database

- `users`, `fastapi_posts` and `votes`
- Each post has a foreign key to its owner. Deleting a user also deletes their posts and votes.
- `votes` uses the post and the user together as its primary key, so one user can vote only once on each post.
- Votes are counted with a LEFT OUTER JOIN and GROUP BY, so posts with no votes still appear.

## Run it

You need Python and PostgreSQL. Create an empty database called `social_media`, then:

```
python -m venv venv
venv\Scripts\activate        # on Mac or Linux: source venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env`, fill in your own values, and run:

```
alembic upgrade head
uvicorn app.main:app --reload
```

Open http://localhost:8000/docs to try every request in the browser.
