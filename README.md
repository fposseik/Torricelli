# Torricelli
A software to determine atomic spatial distribution from normal incidence x-ray standing wave data

### Installation
Torricelli runs with Python 3.14 and PySide6 (Qt 6).

1. Install Python 3.14 from https://www.python.org/downloads/
2. In the Torricelli folder, create a virtual environment and install the required packages:
   ```
   python -m venv .venv
   .venv\Scripts\activate          (Windows)
   source .venv/bin/activate       (Linux, macOS)
   pip install -r requirements.txt
   ```
3. Start Torricelli from the Torricelli folder:
   ```
   python Torricelli.py
   ```



### Files and folders:

* **Torricelli.py**: The main program written in Python 3.14
* **requirements.txt**: The Python packages needed to run Torricelli
* **Example data sets/**: Folder containing few data set to try Torricelli out
* **imports/**: All necessary files needed to run Torricelli (GUI as well as databases)
* **LICENSE**: A copy of the GNU General Public License
