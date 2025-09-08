# Copilot Instructions for React Frontend

## Project Scope

- All code and configuration inside the `frontend` folder is part of a React-based frontend application.
- Use modern React best practices (functional components, hooks, context, etc.).
- Ensure code is modular, readable, and maintainable.

## Coding Standards

- Use TypeScript for all React components and utilities.
- Follow the project's established linting and formatting rules (e.g., ESLint, Prettier).
- Use CSS Modules or styled-components for styling, as configured in the project.
- Prefer composition over inheritance.

## File Structure

- Place all React components in `frontend/src/components`.
- Store pages in `frontend/src/pages`.
- Keep utilities and helpers in `frontend/src/utils`.
- Manage global state using React Context or Redux, as appropriate.

## API Integration

- Use Axios or Fetch API for HTTP requests.
- Store API endpoints and related logic in `frontend/src/api`.
- Handle loading, error, and success states in UI components.

## Testing

- Write unit and integration tests for components and utilities using Jest and React Testing Library.
- Place tests in `frontend/src/__tests__` or alongside components as `.test.tsx` files.

## Accessibility & Performance

- Ensure all UI is accessible (ARIA attributes, keyboard navigation, etc.).
- Optimize components for performance (memoization, lazy loading, etc.).

## Documentation

- Document components and utilities with JSDoc or TypeScript doc comments.
- Update or create README files as needed for new features or changes.

## Commit Messages

- Use clear, descriptive commit messages following the project's conventions.

---
# Copilot Instructions for Python FastAPI Backend

## Project Scope

- All code and configuration inside the `backend` folder is part of a Python FastAPI backend application.
- Use FastAPI for building APIs and related backend services.
- Ensure code is modular, readable, and maintainable.

## Coding Standards

- Use Python 3.9+ type hints throughout the codebase.
- Follow PEP 8 and the project's established linting and formatting rules (e.g., Black, isort, Flake8).
- Organize code using routers, services, models, and schemas.

## File Structure

- Place API route definitions in `backend/app/api`.
- Store Pydantic models and schemas in `backend/app/schemas`.
- Keep database models in `backend/app/models`.
- Place business logic and services in `backend/app/services`.
- Store utility functions in `backend/app/utils`.
- Configuration files should be in `backend/app/core` or `backend/app/config`.

## Database & ORM

- Use SQLAlchemy or Tortoise ORM for database interactions.
- Store database connection and session logic in a dedicated module.
- Use Alembic for database migrations if using SQLAlchemy.
- PostgreSQL is the preferred database; ensure connection strings and credentials are managed securely.

## API Design

- Use Pydantic models for request and response validation.
- Handle errors with FastAPI exception handlers and return appropriate HTTP status codes.
- Document all endpoints using FastAPI's automatic OpenAPI docs.

## Testing

- Write unit and integration tests using pytest.
- Place tests in `backend/tests` or alongside modules as `test_*.py` files.
- Use FastAPI's TestClient for API endpoint testing.

## Security

- Implement authentication and authorization as required (e.g., OAuth2, JWT).
- Validate and sanitize all user input.
- Store secrets and configuration in environment variables or a `.env` file.

## Documentation

- Document endpoints, models, and utilities with docstrings.
- Update or create README files as needed for new features or changes.

## Commit Messages

- Use clear, descriptive commit messages following the project's conventions.