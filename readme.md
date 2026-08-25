
ESTATE UNION DUES TRACKER
=========================

1. PROJECT DESCRIPTION

---

The Estate Union Dues Tracker is a Python package-based application
designed to help a housing estate chairman manage residents and their
monthly union dues.

The program allows the chairman to:

- Register members
- View all registered members
- Record monthly payments
- View a member's payment history
- Keep data after the program is closed
- Keep a readable diary of important activities

2. FOLDER STRUCTURE

---

estate_dues_tracker/
|
|-- main.py
|-- estate_data.json
|-- estate_log.txt
|-- README.txt
|
|-- estate_tracker/
    |
    |-- __init__.py
    |-- members.py
    |-- payments.py
    |-- storage.py
    |-- logger.py

3. MODULE RESPONSIBILITIES

---

main.py
-------

Contains the main menu loop and calls functions from the package.

members.py
----------

Responsible for registering members and displaying member information.

payments.py
-----------

Responsible for recording payments and displaying payment history.

storage.py
----------

Responsible for saving and loading estate data using JSON.

It also handles missing and corrupted JSON files without crashing
the program.

logger.py
---------

Responsible for keeping the estate activity diary.

Every important event is added to estate_log.txt with its date and time.

__init__.py
-------

Makes estate_tracker a Python package.

4. DATA STORAGE

---

The program uses estate_data.json to permanently store information.

This means that closing the program does not erase the estate's
financial information.

When the program starts, it loads the existing JSON data.

If estate_data.json does not exist, the program starts with an empty
data set.

5. DIARY

---

The program uses estate_log.txt as its activity diary.

The diary is a plain text file and can be opened using any normal text
editor.

New events are appended to the end of the file instead of replacing
old events.

Example:

[2026-08-25 13:10:20] Registered member: Anthony Ozio
[2026-08-25 13:15:42] Payment recorded: Anthony Ozio

6. CORRUPTED DATA

---

If estate_data.json has been damaged or contains invalid JSON, the
program does not crash with a Python traceback.

Instead, it displays a warning and starts with a fresh data set.

7. HOW TO RUN

---

Open a terminal in the estate_dues_tracker folder.

Run:

python main.py

8. FIRST RUN

---

The first run does not require an existing data file.

The program automatically starts with an empty member list.

9. REQUIREMENTS

---

Python 3.x

No external Python packages are required.
