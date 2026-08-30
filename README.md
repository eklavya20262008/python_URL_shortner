# 🔗 Python URL Shortener

A simple and lightweight command-line URL Shortener built entirely with **Python Standard Library**.

This project converts long URLs into short, easy-to-use codes and stores them permanently using SQLite. It also supports custom aliases and click tracking.

---

## ✨ Features

- 🔗 Shorten long URLs
- 🔍 Resolve a short code back to the original URL
- 📋 List all shortened URLs
- 💾 Persistent storage using SQLite
- ✅ URL validation
- 🌐 HTTP/HTTPS URL support
- 🔐 Domain existence checking
- 🎯 Custom aliases
- 📊 Click count tracking
- ⚠️ Graceful error handling
- 📦 Uses only Python Standard Library

---

## 🛠️ Technologies Used

This project does not require any external Python packages.

### Python Standard Library

- `argparse` — Command-line argument handling
- `sqlite3` — Persistent database storage
- `secrets` — Secure random short-code generation
- `string` — Letters and digits for short codes
- `urllib.parse` — URL parsing and validation
- `socket` — Domain existence/DNS checking

---

## 📁 Project Structure

```text
├── main.py
├── README.md
├── .gitignore
└── urls.db
```


# 🧪 Examples

## Example 1 — Shorten a URL

Command:

```bash
python main.py shorten https://www.google.com
```
Output:
```
Short code: aB72xP
```
## Example 2 — Resolve a Short Code
Command:

```bash
python main.py resolve aB72xP
```
Output:
```
Original URL: https://www.google.com
```
## Example 3 — List All Shortened URLs
Command:

```bash
python main.py list
```
Output:
```
aB72xP → https://www.google.com | clicks: 1
github → https://github.com | clicks: 2
```
## Example 4 — Create a Custom Alias
Command:

```bash
python main.py shorten https://github.com --alias github
```
Output:
```
Short code: github
```
## Example 5 — Resolve a Custom Alias
Command:

```bash
python main.py resolve github
```
Output:
```
Original URL: https://github.com
```
## Example 6 — Duplicate URL
Command:

```bash
python main.py shorten https://www.google.com
```
Output:
```
Short code: aB72xP
```
## Example 7 — Invalid URL
Command:

```bash
python main.py shorten hello
```
Output:
```
Error: Invalid URL
```
## Example 8 — Non-Existing Short Code
Command:

```bash
python main.py resolve xyz999
```
Output:
```
Error: Short code not found.
```
## Example 9 — Non-Existing Domain
Command:

```bash
python main.py shorten https://this-domain-does-not-exist-987654321.com
```
Output:
```
Error: Invalid URL
```
## Example 10 — Click Count Tracking
Command:

```bash
python main.py resolve aB72xP
```
Output:
```
Original URL: https://www.google.com
```
After resolving the same code multiple times, the click count increases.
```bash
python main.py list
```
Output:
```
aB72xP → https://www.google.com | Resolve count: 3
```
## Example 11 — Data Persistence
Command:

```bash
python main.py shorten https://github.com
```
Output:
```
Short code: K92xLm
```
# Close the program and run it again.
Now resolve the same code:

Command:

```bash
python main.py resolve K92xLm
```
Output:
```
Original URL: https://github.com
```


# 👨‍💻 Author
Eklavya,
Built as a Python Standard Library project.

# 📄 License
This project is created for learning and educational purposes.
