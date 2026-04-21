# Testing & pytest — recap notes

Short guide to what this folder practices: **pytest discovers `test_*.py` files and `test_*` functions**, runs them, and by default **keeps going after a failure** (use `-x` / `--maxfail` to stop early). You only need `import pytest` in a file when you use the `pytest` name (e.g. `pytest.raises`, `@pytest.fixture`). Plugins like **pytest-mock** are **not** in the standard library; they are installed separately and extend pytest (e.g. the `mocker` fixture).

Sections below are **pairs of implementation + test file**, in **filesystem creation order** (the order you went through while learning).

---

## 1. `main.py` · `test_main.py`

**Ideas:** First pytest workflow; **import the code under test**; **`assert`** for expectations; **several tests in one module** (`test_get_weather`, `test_get_weather2`).

**Your comments**

- In `test_main.py`, a **commented-out assert** experiments with a wrong expectation: `#assert get_weather(21) == "cold"`.

---

## 2. `calc.py` · `test_calc.py`

**Ideas:** Multiple asserts in one test; **optional message** after `assert` for clearer failures; **`pytest.raises`** to expect exceptions; **`match=`** as a regex checked against the exception string (substring / pattern, not plain equality unless you anchor it).

**Your comments**

- In `test_add()`, each `assert` includes a **custom message** (e.g. what `2 + 3` should be).

---

## 3. `user_manager.py` · `test_user_manager.py`

**Ideas:** Testing a **class** via an **instance**; **`@pytest.fixture`** to build a fresh `UserManager` per test so tests **do not share mutable state**; **injecting the fixture** as a parameter; **`pytest.raises(ValueError)`** for duplicate-user behavior.

**Your comments**

- On the fixture: `# run this before each test`.
- Fixture docstring: *Creates a fresh instance of UserManager before each test.* (ends with `.:`, likely a small typo.)
- Block comment: isolating tests with a new instance so they **do not interfere**.
- On `test_add_user`: note that **`user_manager` is injected** to get a fresh instance.
- End of file: **`# stopped at 15:26`** with a **YouTube link** for where you paused the tutorial.

---

## 4. `db.py` · `test_db.py`

**Ideas:** Fixture using **`yield`**: setup before the test, **teardown after** (`database.data.clear()`); **`pytest.raises(..., match='...')`** for a specific message; testing **delete** behavior and **`None`** when a user is gone.

**Your comments**

- No distinctive inline notes in these two files beyond standard test/fixture code.

---

## 5. `param.py` · `test_param.py`

**Ideas:** **`@pytest.mark.parametrize`** to run the **same test logic** with many `(input, expected)` pairs (primes); avoids copy-pasting nearly identical tests; trailing comma in the list is a style choice for easier edits.

**Your comments**

- None called out in the files.

---

## 6. `weather_api.py` · `test_weather_api.py`

**Ideas:** **Mocking** `requests.get` so tests do not hit the network; **`mocker.patch`** (pytest-mock) on **`weather_api.requests.get`** (patch **where the name is used**); configuring **`return_value`** / **`json.return_value`**; **`assert_called_once_with`** on the mock.

**Your comments**

- **Module docstrings** in both files explain mocks: fake dependencies so failures reflect **your** code, not outages or flakiness in external APIs.

---

## 7. `sqlite_db.py` · `test_sqlite_db.py`

**Ideas:** Mocking **`sqlite3.connect`** so no real DB file is required; chaining **`return_value.cursor.return_value`** to reach the cursor; asserting **`connect`** and **`execute`** were called with expected arguments.

**Your comments**

- `#import pytest` at the top of `test_sqlite_db.py` — pytest still runs because this file does not need the `pytest` name for the shown test.

---

## 8. `service.py` · `test_service.py`

**Ideas:** **Dependency injection** (`UserService` takes an `APIClient`); **`mocker.Mock(spec=APIClient)`** for a typed fake; stubbing **`get_user_data.return_value`**; testing the service **without** a real HTTP client.

**Your comments**

- `# Assume this is in my_module.py` next to the import — reminder-style note (the code actually lives in `service.py`).

---

## 9. `flask_api.py` · `test_flask_api.py`

**Ideas:** **`app.test_client()`** for HTTP-style tests **in process**; **`TESTING` config**; **`@pytest.fixture`** yielding the client; **`POST`** with `json=`, **`response.status_code`**, **`response.json`**. **`test_get_user`** currently only **POSTs** a user as setup; a full recap often adds **`client.get('/users/...')`** and asserts on status and JSON.

**Your comments**

- In `flask_api.py`, module docstring: **framework-specific testing** (Flask vs FastAPI vs Django).
- In `test_flask_api.py`, fixture docstring has a typo: **“tetst client”** instead of “test client”.

---

## Running tests

Use the pytest CLI, not the shell builtin `test`:

```bash
pytest
pytest path/to/test_file.py
```

Add -v option to display each test name and result individually

---

*Section order follows **file creation (birth) timestamps** on this machine as of the README write-up; if you reorder files, that order is only approximate.*
