# 📦 Python Module - Riwi (Inventory & Sales Systems)

This repository contains the progress and projects developed during the Python module at Riwi. The project has evolved from basic console scripts to a modular system with data persistence.

## 📅 Weekly Deliverables

### 🔹 Week 1: Basic Sales Registry
Initial approach to programming logic in Python, focusing on data capture and validation.

*   **Requirements met**:
    *   Mandatory input for:  **Name, Price, and Quantity**.
    *   **Data Validation**:while loops to retry input if price or quantity are less than or equal to zero.
    *   **Accurate Calculation:**: Automatic processing of the total cost per product.
    *   **Flowchart**: Design reflecting Input, Processing, and Output phases.
    *   **Clean Code**: Commented structure with no syntax errors.

### Week 2: Modular Inventory System
Evolution toward a more complex application using advanced data structures and modularization.
*   **Requirements met**:
    *   **Interactive Menu**:Main loop that keeps the program active until the user chooses to exit.
    *   **Data Structure**: Product storage using a **List of Dictionaries**.
    *   **Error Handling**: Use of `try-except` blocks to manage invalid options without crashing the program.
    *   **CInventory Calculations**: Function to display the total accumulated value and the count of registered products.
    *   **Modularization**: Code divided into independent functions, highly readable and commented in English.

### 🔹 Final Project (Current):
The current system integrates all previous features and adds:
*   **Search and Update:**: Locating and modifying existing products.
*   **Safe Deletion:**:  Removing items without affecting the integrity of the list.
*   **CSV Persistence:**: Functions to  `Save` and `Load`  data from external files, preventing data loss when closing the program.
  
## 🚀  How to Run the Programs
Each week has its own entry point or is integrated into the main flow:

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/Python_module_riwi.git
    ```
2.  **Run the main program**:
    ```bash
    python main.py
    ```

## 🛠️ Technologies Used
*   **Language**: Python 3.x
*   **Libraries**: `csv` (data management), `os` (file verification), `math`.
*   **Version Control**: Git & GitHub.

## 👤 Author
*   **Mauricio Onofre** - [onomauri](https://github.com)

---
*Projects developed for Riwi - 2026*
