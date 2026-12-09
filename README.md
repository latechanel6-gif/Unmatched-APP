# Unmatched-APP

A REST API backend for an informational and interactive web application dedicated to the tabletop game **Unmatched**.

The application is designed to help players explore the game's content, browse available sets and boxes, view heroes, cards, and abilities, and eventually train their knowledge of the game.

## Language & Audience

The primary language of the application will be **Ukrainian**. The project is primarily aimed at the Ukrainian Unmatched community, with a focus on providing accessible and structured game information for Ukrainian-speaking players.

## Features

- Browse available game sets and boxes.
- Retrieve detailed information about individual heroes.
- Explore hero cards and abilities.
- Search and filter game content.
- Structured access to game data through a REST API.

## Tech Stack

- **Python**
- **FastAPI** — REST API framework.
- **SQLAlchemy** — ORM and database interaction.
- **PostgreSQL** — relational database.
- **Alembic** — database migrations.
- **Pydantic** — data validation and response schemas.

## Architecture

The application follows a layered architecture, separating API endpoints, database models, repositories, and response schemas.

```text
app/
├── api/           # API endpoints and dependencies
├── core/          # Configuration, database and security
├── models/        # SQLAlchemy models
├── repositories/  # Database access layer
├── schemas/       # Pydantic schemas
└── main.py        # Application entry point

alembic/           # Database migrations
tests/             # Tests
```

## Development Status

The core business logic for the main game-related features is mostly implemented. Only a subset of the planned API endpoints is currently available.

User authentication, registration, and additional application features are planned for future development.

## Getting Started

Setup and installation instructions will be added as the project configuration is finalized.