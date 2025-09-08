---
applyTo: 'frontend/**'
---
#### Frontend
- To add a new view/page:
    1. Create a React component in `frontend/src/pages/`.
    2. Add a route for it in `frontend/src/App.jsx` using `react-router-dom`.
- To fetch or send data to the backend, use `fetch` or `axios` in your components.
- Use `useState` for local state and Context API or a state manager for global state.
- Use route variables with `react-router-dom` for dynamic pages.
- Update navigation to link to new routes as needed.
- Store sensitive data like API keys in environment variables (e.g., `.env` file) and ensure they are included in `.gitignore`.
- Ensure to handle loading and error states for better UX.
- For styling, use CSS modules, styled-components, or any preferred method.
- Follow best practices for React development, including component reusability and separation of concerns.
- Write clean, maintainable code with proper comments and documentation.