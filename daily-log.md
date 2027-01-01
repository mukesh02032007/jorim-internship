# Internship Daily Log

### Day 1 — Dec 8, 2026
* **Done:** Installed Python, Git, VS Code (GitLens), PostgreSQL + pgAdmin; created `.venv`; pushed first practice program to GitHub.
* **Problems and fixes:** `py` was not recognized because Python came from the Microsoft Store. Used `python` instead.
* **Learned:** A venv keeps each project's packages separate. `.gitignore` stops files like `.venv` and `.env` from being uploaded.
* **Next:** Data structures, file handling, OOP; start the CLI expense tracker.

### Day 2 — Dec 9, 2026
* **Done:** Practised Python data structures (list, tuple, set, dict, comprehensions). Completed 5 exercises: word counter (dict and `Counter`), remove duplicates keeping order, two lists to a dict with `zip`, top scorer from a dict, and a comprehension drill.
* **Learned:** `list(set(x))` loses order, so use a set plus a loop. `b = a` doesn't copy a list; both names point to the same list. `zip` pairs two lists, and `Counter` replaces a manual counting loop.
* **Next:** File handling (CSV and JSON) and exceptions, then OOP.

### Day 3 — Dec 11, 2026
* **Done:** Practised file handling and exceptions. Built a marks program: read `marks.csv` with `csv.DictReader`, skipped bad rows (blank mark, "absent") using `try/except ValueError` and counted them, printed average, highest and lowest, wrote results to `report.json`, and handled a missing file without crashing.
* **Problems and fixes:** None
* **Learned:** `with open(...)` closes the file automatically. Real data is messy, so a program should skip or report bad rows instead of crashing. `csv.DictReader` gives each row as a dict, and `json.dump` writes results to a file.
* **Next:** start the CLI expense tracker.

### Day 4 — Dec 11, 2026
* **Done:** Practised OOP in Python: `BankAccount` (deposit and withdraw with validation), `SavingsAccount` (inheritance), and an `Expense` class. Started the CLI expense tracker with a menu loop and JSON storage.
* **Learned:** A class should protect its own rules, so `withdraw()` blocks a negative balance instead of relying on the caller. `@property` gives read-only access to a value. Inheritance reuses a parent class's code. Custom exceptions give clear errors.
* **Next:** Continue the expense tracker with the Python libraries topic (`requests`, `pandas` basics), and add unit tests.

### Day 5 — Dec 16, 2026
* **Done:** Built `BankAccount`, `SavingsAccount` (inheritance) and an `Expense` class. Built a CLI expense tracker with JSON save and load.
* **Problems and fixes:**  Empty expenses.json caused JSONDecodeError (deleted it).
* **Learned:** `@property`, inheritance, custom exceptions, `__str__` and `@classmethod`. A class should enforce its own rules.
* **Next:** Continue the expense tracker: input validation, split into `models.py`, `storage.py` and `main.py`, and write unit tests.

### Day 6 — Dec 18, 2026
* **Done:** Finished the expense tracker: handled empty or missing `expenses.json` in code, added delete expense and total per category, validated input (negative amounts, empty titles, non-numeric input), split the code into `models.py`, `storage.py` and `main.py`, and wrote unit tests in `test_expenses.py` run with `python -m unittest`.
* **Learned:** Keeping models, storage and the menu in separate files makes each part easier to test and change. Tests catch breakage when code changes. Validation belongs in the class, not only in the menu.
* **Next:** Week 3 libraries: `requests`, BeautifulSoup, pandas basics, then concurrency.

### Day 7 — Dec 20, 2026
* **Done:** Practised `requests`, BeautifulSoup and pandas. Fetched JSONPlaceholder posts and counted posts per `userId`. Scraped `books.toscrape.com` (pages 1–3) into `books.csv`. Cleaned the prices and ran summary stats in pandas.
* **Problems and fixes:** `requests.py` shadowed the library, so I renamed it `api_demo.py`. `Counter` needs an iterable, so I used a generator. `Â£` turned prices into `NaN`, so I stripped non-numeric characters with a regex.
* **Learned:** Never name a script after a library. Use a `User-Agent` and `time.sleep()` when scraping. `drop_duplicates()` and `dropna()` return a new DataFrame, so assign the result back.
* **Next:** Concurrency with `ThreadPoolExecutor`, then the Pillow image resizer.

### Day 8 — Dec 22, 2026
* **Done:** Practised concurrency with `ThreadPoolExecutor` in `practice/Concurrency/thread_pool.py`. Benchmarked sequential vs 8-worker threaded API fetches (`jsonplaceholder.typicode.com`), downloaded 10 images concurrently into `images/`, and added per-item error handling with an intentional 404 URL.
* **Problems and fixes:** Added a `dict` (`{future: index}`) around `as_completed()` so failed downloads report their exact index instead of crashing the batch.
* **Learned:** Use `ThreadPoolExecutor` for I/O-bound tasks. `ex.submit()` + `as_completed()` yields results fastest-first and allows per-item `try/except`, while `ex.map()` keeps input order but fails the whole batch on one error. Use `Path(__file__).parent` and `write_bytes()` for saving binary image data.
-Sequential: 11.18s | Threaded (8 workers): 2.15s (speed up: 5.19x faster).
* **Next:**Pillow image resizer.

### Day 9 — Dec 25, 2026
* **Done:** Built a bulk Pillow image resizer (`practice/Concurrency/image_resizer.py`) with `thumbnail()`, RGBA/P to RGB conversion, JPEG export, `argparse` (`--width`, `--quality`) and `[done/total]` progress. Benchmarked `ThreadPoolExecutor` vs `ProcessPoolExecutor`.
* **Problems and fixes:** `FileNotFoundError` fixed with `Path(__file__).parent`; `".webg"` typo fixed to `".webp"`. Added `if __name__ == "__main__":` for Windows process spawning and passed `(path, width, quality)` as a tuple.
* **Learned:** Pillow's encoder name must be `"JPEG"`. On 10 images, threads took 0.08s vs 0.92s for processes, because spawn overhead dominates small batches.
* **Next:** HTML, CSS and a responsive page

### Day 10 — Dec 27, 2026
* **Done:** Built a responsive one-page portfolio (`web/index.html`, `web/style.css`) with nav links, about section, skills table, three flexbox project cards with GitHub links and a contact form.
* **Problems and fixes:**  email input's `name="name"` changed to `"email"`; added the missing submit button.
* **Learned:** `justify-content` aligns along the main axis and `align-items` along the cross axis. `flex-wrap` lets the cards stack on narrow screens.
* **Next:** Bootstrap and JavaScript (the contact form doesn't send data yet)

### Day 11 — Dec 30, 2026
* **Done:** Replaced custom CSS with Bootstrap 5 (`web/index.html`, `web/script.js`) to build a responsive navbar, project card grid (`row`/`col-md-4`), and contact form. Added JavaScript form validation for empty fields and email format, tested it, and pushed `web/` to GitHub.
* **Problems and fixes:** Moved the `<script>` tags to the bottom of `<body>` so `script.js` runs after the HTML loads, and renamed the form's ID from `contact` to `contact-form` to fix a duplicate ID conflict with `<section id="contact">`.
* **Learned:** JavaScript variables, functions, the DOM (`getElementById`), and click/submit events. `e.preventDefault()` stops the form's default reload, `classList.toggle()` controls Bootstrap's `is-invalid` error state, and client-side validation isn't secure on its own without server-side checks.
* **Next:** SQL basics (SELECT, WHERE, JOIN, GROUP BY), then Django.

### Day 12 — Dec 31, 2026
* **Done:** Created inventory_db with category and product tables; 30 SQL exercises.
* **Problems and fixes:** None
* **Learned:** JOIN returns only matching rows; LEFT JOIN keeps all left table rows. WHERE filters rows, HAVING filters groups.
* **Next:** Django setup and first project

### Day 13 — Jan 1, 2027
* **Done:** Started the `smart_inventory` Django project (`config/` and `inventory/`), configured `.env` with `django-environ`, registered `inventory` in `INSTALLED_APPS`, connected PostgreSQL (`inventory_db`), ran all 18 initial migrations, and created a superuser to test `/admin`.
* **Problems and fixes:** Forgot the PostgreSQL password for `jorim_user`; reset it in pgAdmin under Login/Group Roles → Properties → Definition and updated `DATABASE_URL` in `.env`.
* **Learned:** The `.` in `startproject config .` prevents an extra nested folder. `config/` holds site-wide settings while `inventory/` is one feature. Using `.env` with `DATABASE_URL` keeps credentials out of code.
* **Next:** Build `Category` and `Product` models in `inventory/models.py`, then run `makemigrations` and `migrate`.