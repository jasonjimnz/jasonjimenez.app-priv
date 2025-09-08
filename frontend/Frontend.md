# Frontend.md

## How to Create a New View

1. **Create a Component:**
   - In `src/pages/`, create a new file, e.g., `MyNewPage.jsx`.
   - Export a React component from this file.
   - Example:
     ```jsx
     export default function MyNewPage() {
       return <div>My New Page</div>;
     }
     ```

2. **Add to Router:**
   - Open `src/App.jsx` (or wherever your routes are defined).
   - Import your new page and add a `<Route />` for it using `react-router-dom`.
   - Example:
     ```jsx
     import MyNewPage from './pages/MyNewPage';
     // ...existing code...
     <Route path="/my-new-page" element={<MyNewPage />} />
     ```

## How to Use Data from the State

- Use React's `useState` for local state:
  ```jsx
  import { useState } from 'react';
  const [value, setValue] = useState(initialValue);
  ```
- For global state, use Context API or a state manager (if configured).
- Access state in your component and update as needed.

## How to Send and Receive Data from the API

- Use `fetch` or a library like `axios` to interact with your FastAPI backend.
- Example using `fetch`:
  ```jsx
  // GET request
  useEffect(() => {
    fetch('/api/ping')
      .then(res => res.json())
      .then(data => setPingResponse(data));
  }, []);

  // POST request
  fetch('/api/endpoint', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ key: value })
  })
    .then(res => res.json())
    .then(data => setResult(data));
  ```
- Handle loading and error states for better UX.

## How to Apply Variables into the Routing

- Use route parameters in `react-router-dom`:
  - Define a route with a variable: `<Route path="/user/:userId" element={<UserPage />} />`
  - Access the variable in your component:
    ```jsx
    import { useParams } from 'react-router-dom';
    const { userId } = useParams();
    ```
- Use this variable to fetch data or render dynamic content.

## Extending the Frontend Application

- **Add new pages** by following the steps above.
- **Connect to new API endpoints** by creating functions that use `fetch` or `axios`.
- **Use route variables** to create dynamic pages.
- **Update navigation** (e.g., in a navbar) to link to new routes.
- **Reuse components** and state management patterns for consistency.

---

For more details, see the project README or the code in `src/pages/` and `src/App.jsx`.
