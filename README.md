# Student Marks Analyser

A Python application that collects student course marks, stores them in a MySQL database, and generates visual bar charts to compare student performance per module.

## Features
* **Database Integration:** Connects to a local MySQL database to create tables and persistently store student names and course marks.
* **Interactive Data Entry:** Accepts continuous user input via the command line until the user types `done`.
* **Performance Visualisation:** Processes stored records using `pandas` and generates a bar chart with `matplotlib` displaying each student's mark for a specific course/module.

## Technologies Used
* **Language:** Python
* **Libraries:** `pandas`, `matplotlib`, `mysql-connector-python`
* **Database:** MySQL

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd student-mark-analyser
   ```

2. **Install required packages:**
   ```bash
   pip install pandas matplotlib mysql-connector-python
   ```

3. **Configure the database:**
   * Ensure your local MySQL server is running.
   * Open `markAnly(2.0).py` and update the `mysql.connector.connect()` credentials (`host`, `user`, `password`) to match your local setup.

4. **Run the application:**
   ```bash
   python "markAnly(2.0).py"
   ```
