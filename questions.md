### 1. Core FastAPI Concepts

**1. What is FastAPI?** A modern, fast Python web framework based on Starlette (for web routing) and Pydantic (for data validation). Its main advantages are speed, automatic docs, and strict type checking.
**2. How does it achieve high performance?** By utilizing ASGI (Asynchronous Server Gateway Interface) via Starlette, allowing non-blocking I/O operations.
**3. Path vs. Query parameters?** Path parameters are part of the URL route (e.g., `/users/{id}`). Query parameters are appended after a `?` (e.g., `/users?limit=10`).
**4. Optional query parameter?** Define it with a default value of `None`, e.g., `limit: int | None = None` (or `Optional[int] = None`).
**5. Role of Uvicorn?** It is the lightning-fast ASGI web server implementation that actually runs the FastAPI application.
**6. Automatic API docs?** FastAPI inspects your Pydantic models and route signatures to automatically generate OpenAPI schemas.
**7. Two types of docs?** Swagger UI (interactive) and ReDoc (clean, read-only documentation).
**8. Dependency Injection (DI)?** A pattern where FastAPI automatically provides ("injects") required components (like DB sessions or user tokens) into your route functions.
**9. How to use `Depends`?** Pass a function to `Depends()`. FastAPI runs that function and passes its return value into your route parameter: `db: Session = Depends(get_db)`.
**10. Yielding a DB session?** Use a generator function with `yield` instead of `return` in your dependency so the session can be closed cleanly after the request finishes.
**11. What is middleware?** Code that runs before every request and after every response. Implemented for CORS using `app.add_middleware(CORSMiddleware, ...)`.
**12. HTTP exceptions?** Raise `HTTPException(status_code=..., detail=...)`. FastAPI catches it and returns the correct JSON error.
**13. Custom Response?** Yes, you can return `HTMLResponse`, `JSONResponse`, `FileResponse`, or `StreamingResponse` directly.
**14. Role of `APIRouter`?** It allows you to split routes across multiple files and import them into `main.py`, enabling a modular, scalable folder structure.
**15. Background tasks?** Inject `BackgroundTasks` into your route and use `background_tasks.add_task(my_func, arg)` to run logic after the HTTP response is sent.
**16. File uploads?** Use `UploadFile` from FastAPI, which provides an async interface to read file streams without consuming all your RAM.
**17. Form fields vs JSON?** JSON is sent as `application/json`. Form fields use `application/x-www-form-urlencoded` or `multipart/form-data`, defined using `Form(...)` in the route signature.
**18. Dynamic status codes?** Add `response: Response` to your route parameters and modify it: `response.status_code = status.HTTP_201_CREATED`.
**19. `tags` parameter?** It is used in the `@app.get(tags=["Users"])` decorator to group related endpoints together in the Swagger UI.
**20. Raw Request object?** Inject `request: Request` into your route function to access raw headers, IP addresses, or the raw body.

### 2. Pydantic & Data Validation

**21. What is Pydantic?** A data validation and settings management library utilizing Python type annotations, fundamentally powering FastAPI's request/response parsing.
**22. Validate email?** Use the `EmailStr` type from `pydantic[email]`.
**23. BaseModel vs @dataclass?** `BaseModel` actively validates and coerces data at runtime and generates JSON schemas. Built-in dataclasses primarily store data without strict runtime validation (though Pydantic does support them).
**24. Default/Factory?** Assign standard defaults (`age: int = 18`) or use `Field(default_factory=datetime.utcnow)` for dynamic defaults.
**25. `Field` function?** Used to add validation constraints (like `gt=0`, `max_length=50`) and metadata (like descriptions) to model attributes.
**26. Custom `@field_validator`?** A decorator used inside a Pydantic class to run custom Python validation logic on specific fields before the model is instantiated.
**27. `model_dump()` vs `model_dump_json()`?** `model_dump()` returns a Python dictionary; `model_dump_json()` returns a JSON-formatted string.
**28. Map DB `_id` to `id`?** Use `Field(alias="_id")` combined with `populate_by_name=True` in the `model_config`.
**29. `exclude_unset=True`?** When dumping a model, it only includes fields explicitly set by the user, crucial for partial PUT/PATCH requests so you don't overwrite DB fields with `None`.
**30. ValidationError?** Raised by Pydantic when data fails validation. FastAPI intercepts it and returns an HTTP 422 Unprocessable Entity.
**31. Nested JSON?** Define a Pydantic model and use it as the type hint for an attribute inside another Pydantic model.
**32. `model_config`?** A dictionary or ConfigDict inside a model to configure behavior, like `extra="forbid"` to reject unknown fields.
**33. Type coercion?** If an integer is expected but the string `"42"` is received, Pydantic automatically coerces (converts) it to the integer `42`.
**34. Use of `Annotated`?** (Python 3.9+) It cleanly attaches Pydantic `Field` metadata or dependencies to a type without cluttering the default value assignment (e.g., `id: Annotated[int, Field(gt=0)]`).
**35. List of models?** Set the request body type hint to `List[MyModel]`.

### 3. Asynchronous Programming in Python

**36. `def` vs `async def`?** `async def` runs on the main event loop. Standard `def` is offloaded by FastAPI to an external thread pool to prevent blocking.
**37. When to use `def`?** Use it when interacting with synchronous blocking libraries (like standard `pymongo`, `requests`, or heavy CPU math).
**38. Python Event Loop?** The core of `asyncio`; it orchestrates when asynchronous tasks run, pausing them when waiting for I/O and resuming them when ready.
**39. Blocking inside `async def`?** If you use `time.sleep()` in `async def`, it freezes the _entire server_, preventing any other users from getting a response.
**40. Concurrent requests?** When an `async def` hits an `await` (like a DB query), it yields control to the event loop, which processes other users' requests until the DB replies.
**41. ASGI vs WSGI?** ASGI supports asynchronous code and WebSockets natively, whereas WSGI (like Flask/Django traditionally) is strictly synchronous.
**42. Sync drivers in FastAPI?** You can use them, but you _must_ use standard `def` routes so FastAPI puts them in a thread pool, avoiding an event loop freeze.
**43. Thread pools?** A background collection of worker threads FastAPI uses to safely execute blocking `def` functions without stopping the async event loop.
**44. The `await` keyword?** It tells Python to pause execution of the current function and wait for a coroutine to finish, allowing the event loop to do other work.
**45. Startup/Shutdown?** Use the `lifespan` context manager in your FastAPI app definition to yield when the app starts and clean up after the yield when it shuts down.
**46. AnyIO?** An asynchronous compatibility layer. FastAPI uses it under the hood to ensure it works smoothly with both `asyncio` and `trio`.
**47. I/O-bound vs CPU-bound?** I/O-bound is waiting for networks/databases (perfect for async). CPU-bound is heavy processing like image rendering (blocks the loop).
**48. Handling CPU-bound tasks?** Pass the function to `starlette.concurrency.run_in_threadpool`, or better, offload it entirely to a worker queue like Celery.
**49. Forgetting `await`?** Your variable will hold an unexecuted `coroutine` object instead of the actual data, causing immediate crashes when you try to use it.
**50. Asyncio vs Node.js?** Node uses an implicit event loop (callbacks/Promises everywhere). Python requires explicit `async/await` syntax to yield control.

### 4. Databases & MongoDB Integration

**51. Why `motor` over `pymongo`?** Motor is natively asynchronous, meaning MongoDB network calls won't block FastAPI's event loop.
**52. Connection pools?** Initialize the Motor client once during the app's `lifespan` startup event, and reuse that global client across all requests.
**53. DB Hierarchy?** A Database contains Collections (like tables), which contain Documents (like rows, structured as BSON/JSON).
**54. Query by ObjectId?** Convert the string to a BSON ObjectId: `collection.find_one({"_id": ObjectId(string_id)})`.
**55. Invalid string exception?** `bson.errors.InvalidId`. You must catch this to prevent 500 Server Errors on bad user inputs.
**56. Pagination?** Chain Motor commands: `collection.find().skip(20).limit(10)`.
**57. Upsert?** Use `update_one({"_id": id}, {"$set": data}, upsert=True)`. Updates if found, creates if not.
**58. Async Cursor?** MongoDB returns a cursor. In Motor, convert it via `await cursor.to_list(length=100)`.
**59. Creating indexes?** Run `collection.create_index("email", unique=True)` during the `lifespan` startup event.
**60. Aggregation?** Pass an array of stages to `collection.aggregate([{"$match": ...}, {"$group": ...}])`.
**61. Clean shutdown?** Call `client.close()` inside the teardown phase of the `lifespan` context manager.
**62. `$set` operator?** It updates only the specified fields. Omitting it overwrites the entire document, erasing data you didn't include.
**63. Environment variables?** Use `pydantic-settings` to load different `.env` files, providing a validated `Settings` class for DB URIs.
**64. SQLAlchemy vs Motor?** SQLAlchemy is an ORM for relational DBs (requires strict tables/migrations). Motor is for schemaless NoSQL.
**65. Migrations in MongoDB?** Though schemaless, you write Python scripts to update old documents to match new Pydantic schema requirements.

### 5. Security & Authentication

**66. OAuth2 natively?** FastAPI has built-in `OAuth2PasswordBearer` that extracts the token from the `Authorization` header automatically.
**67. JWT parts?** Header (algorithm), Payload (claims/data), Signature (verification). It proves data integrity without storing sessions in the DB.
**68. Verify user dependency?** Create a dependency that reads the token, decodes it with the secret key, fetches the user from the DB, and yields the user object.
**69. CORS?** Cross-Origin Resource Sharing. Browsers block frontend apps from calling APIs on different domains unless the API explicitly allows it via `CORSMiddleware`.
**70. Hashing passwords?** Never store plaintext. Use `passlib` with `bcrypt` algorithm to hash passwords on signup and verify them on login.
**71. RBAC?** Read the user's `role` from the JWT or DB in your dependency, and raise a 403 Forbidden if they aren't an admin.
**72. Basic Auth vs Bearer?** Basic sends Base64 encoded username/password on every request. Bearer sends a JWT token obtained after login.
**73. Prevent NoSQL Injection?** Pydantic naturally prevents this by strictly enforcing data types, stopping users from passing malicious MongoDB operator dictionaries (like `{"$gt": ""}`) in JSON fields.
**74. Managing secrets?** Never hardcode. Use `.env` files excluded from Git, and inject them via CI/CD secrets (like GitHub Actions) or AWS Secrets Manager.
**75. Rate limiting?** Use tools like Redis combined with the `slowapi` library to limit requests per IP.

### 6. Testing, Deployment & DevOps

**76. Unit testing?** Use `pytest`. It pairs seamlessly with FastAPI.
**77. TestClient?** A class imported from `fastapi.testclient` that wraps your app, allowing you to make mock HTTP requests directly to your routes without spinning up a real server.
**78. Mocking DBs?** Use `app.dependency_overrides[get_db] = override_get_db` to inject a test database or a mocked object during tests.
**79. Uvicorn vs Gunicorn?** Uvicorn runs a single async process. Gunicorn is a robust process manager that can run _multiple_ Uvicorn workers to utilize multi-core CPUs.
**80. Gunicorn configuration?** Run `gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker` to spin up 4 async workers.
**81. Dockerfile steps?** Use a slim Python image -> Copy `requirements.txt` -> `pip install` -> Copy app code -> Expose port 8000 -> CMD run Uvicorn.
**82. Env in Docker?** Pass them at runtime using `docker run --env-file .env` or configure them in a `docker-compose.yml` file.
**83. Reverse proxy?** Nginx sits in front of Gunicorn/Uvicorn to handle SSL/HTTPS termination, serve static files, and protect against direct web attacks.
**84. K8s Readiness Probe?** Create a simple `@app.get("/health")` endpoint that returns `{"status": "ok"}` and verifies the DB connection.
**85. CI/CD pipeline?** Code Push -> GitHub Actions runs `flake8` (lint) -> runs `pytest` -> builds Docker image -> pushes to DockerHub -> triggers server deployment.

### 7. Architecture & Comparisons

**86. FastAPI vs Express?** Express relies heavily on a chain of middleware for logic/validation. FastAPI centralizes validation (Pydantic) and logic injection (Dependencies), relying strictly on Python type hints.
**87. DI vs NestJS?** NestJS uses heavily Object-Oriented, Class-based providers and decorators. FastAPI DI is highly functional and function-based.
**88. Pydantic vs TypeScript?** TS types disappear at compile time; they don't protect your API from bad incoming JSON. Pydantic validates data actively at _runtime_.
**89. WebSockets?** FastAPI has native support. Define a route with `@app.websocket("/ws")` and `await websocket.accept()`.
**90. Monolith vs Microservices?** Monolith uses `APIRouter` to group domains in one repo. Microservices deploy entirely separate FastAPI apps that communicate via HTTP or Kafka.
**91. Repository Pattern?** Abstracting DB queries out of `routes.py` into dedicated classes (e.g., `UserRepository.get_by_id()`), making code highly testable.
**92. Standardized logging?** Use Python's built-in `logging` module, configure it to output JSON logs for tools like Datadog or ELK stack.
**93. Redis caching?** Store heavy database query results in Redis with an expiration time. Check Redis first before querying MongoDB.
**94. `@on_event` vs `lifespan`?** `@on_event` is deprecated. `lifespan` uses standard Python context managers (`yield`), allowing variables (like DB clients) to be shared directly with the app state.
**95. App State?** Store global instances using `app.state.my_model = model` in lifespan, and access via `request.app.state.my_model` in routes.
**96. Server-Sent Events (SSE)?** Yes, use `StreamingResponse` with an async generator to push real-time text events to the client.
**97. Highly scalable endpoint?** Instead of writing directly to the DB, push the request payload to a RabbitMQ/Kafka queue and return a 202 Accepted. A background worker handles the actual write.
**98. Timezone pitfalls?** Naive datetimes. Always use UTC (`datetime.now(timezone.utc)`) and convert to local time only on the frontend.
**99. API Versioning?** Group endpoints using routers, applying prefixes like `app.include_router(v1_router, prefix="/api/v1")`.
**100. Node to FastAPI challenge?** Shifting mindsets from implicit concurrency to explicit thread blocking. In Node, `fs.readFile` is async by default; in Python, standard `open()` is blocking and must be handled via threadpools or asynchronous libraries.
