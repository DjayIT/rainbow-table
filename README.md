🌈 Rainbow Table Generator 🌈
=============================

Overview
--------

`rainbow-table` is a simple console application that generates rainbow tables, which are used in cracking password hashes. This project demonstrates understanding of hash functions and the principles behind rainbow table attacks.

Key Features
------------

* Generates customizable rainbow tables with user-defined parameters such as:
	+ Hash function (e.g., MD5, SHA1)
	+ Chain length
	+ Number of columns in the table
	+ Path to store the generated table files
* Provides an easy-to-use command line interface

How To Run
----------

1. Clone this repository to your local machine.
2. Install Python 3.x, if not already installed.
3. Make sure you have the required libraries by running: `pip install -r requirements.txt`
4. Run the script using the command: `python rainbow.py [options]`
   For detailed usage and options, run: `python rainbow.py --help`

Skills Demonstrated
-------------------

* Familiarity with hash functions and their vulnerabilities
* Understanding of rainbow table theory and implementation
* Proficiency in Python scripting
* Experience with command line interfaces and argument parsing

Folder Structure
----------------

```diff
- .gitignore
- rainbow.py       # Rainbow table generator
- requirements.txt  # Required libraries for the project
- README.md        # This file, providing an overview of the project
```

Disclaimer
----------

This project is intended for educational and testing purposes only. Using rainbow tables to crack passwords without proper authorization is illegal and unethical. Always ensure you have explicit permission before attempting any kind of penetration testing or security assessments.