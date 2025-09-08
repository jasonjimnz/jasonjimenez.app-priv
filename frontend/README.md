
# React Frontend for FastAPI Backend

This project is a React frontend built with Vite and pnpm. It includes:
- A homepage (`/`)
- A page with a form to call the FastAPI backend (`/form`)
- A view for calling the `ping` endpoint and storing the response (`/ping`)

## Getting Started

1. Install dependencies:
	```sh
	pnpm install
	```
2. Start the development server:
	```sh
	pnpm run dev
	```

## Project Structure
- `src/pages/HomePage.jsx`: Homepage
- `src/pages/FormPage.jsx`: Form to call backend
- `src/pages/PingPage.jsx`: Calls the `ping` endpoint and stores response

## Backend
- The backend is a FastAPI project in the `backend` folder.
- Make sure the backend is running before using the frontend features that call it.

## Routing
This project uses `react-router-dom` for navigation between pages.
