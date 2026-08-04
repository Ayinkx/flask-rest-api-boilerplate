# Flask REST API Boilerplate

A minimal, clean starting point for building REST APIs with Flask.

## Features

- In-memory item store with full CRUD (list, create, get, delete)
- JSON request/response handling with proper status codes
- Project structure ready to grow into a real app
- Tests included with pytest

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # macOS/Linux
pip install -r requirements.txt
```

## Run

```bash
python app.py
```

The server starts on `http://127.0.0.1:5000`.

## API

| Method   | Endpoint            | Description                     |
| -------- | ------------------- | ------------------------------- |
| `GET`    | `/api/items`        | List all items                  |
| `POST`   | `/api/items`        | Create an item (`{"name": "..."}`) |
| `GET`    | `/api/items/<id>`   | Get a single item               |
| `DELETE` | `/api/items/<id>`   | Delete an item                  |

## Example

```bash
curl http://127.0.0.1:5000/api/items
curl -X POST http://127.0.0.1:5000/api/items -H "Content-Type: application/json" -d '{"name": "first item"}'
```

## Tests

```bash
pytest
```

## License

[MIT](LICENSE)
