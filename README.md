# 🎬 Movie Knowledge Graph

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![JSON](https://img.shields.io/badge/JSON-000000?style=for-the-badge&logo=json&logoColor=white)

> **Course:** BSc Advanced Programming (Workshop)
> **Status:** Complete

A CLI-based tool that builds an in-memory knowledge graph from a dataset of movies, actors, and directors. It allows users to query relationships between entities, such as finding all directors an actor has worked with or listing different versions of the same movie.

## 🚀 Key Features

* **Data Parsing:** Loads and structures raw JSON data into `Movie`, `Actor`, and `Director` objects.
* **Relationship Mapping:** Dynamically links actors and directors to movies, creating a bi-directional graph structure.
* **Search & Query:**
    * Find all movies by a specific Actor or Director.
    * Discover "Collab Networks" (e.g., which directors has Actor X worked with?).
    * Filter movies by **Year** or **Genre**.
    * Detect movie remakes (movies with the same name but different years).

## 🛠 Tech Stack

* **Language:** Python 3
* **Concepts:** Object-Oriented Programming (OOP), Inheritance, File I/O, Data Structures.
* **Data Source:** JSON

## 💻 How to Run

1.  **Clone the repository**
    ```bash
    git clone [https://github.com/Eh-Ho/movie-knowledge-graph.git](https://github.com/Eh-Ho/movie-knowledge-graph.git)
    ```
2.  **Navigate to the directory**
    ```bash
    cd movie-knowledge-graph
    ```
3.  **Run the script**
    ```bash
    python "Knowledge Graph.py"
    ```

## 🎮 Usage Example

When you run the application, you will see the interactive menu:

```text
_______________________________________________________________
Choose a task by entering the corresponding number:
1- List all movies of a director
2- List all movies of an actor
3- List all directors with whom a given actor has worked
4- List all actors who have starred in a particular movie
...