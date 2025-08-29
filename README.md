# Morningstar Fund Data API

This is a portfolio project that demonstrates how to build a Node.js-based REST API that integrates JavaScript and Python to fetch and process financial data.

The project uses an Express server written in Node.js, which executes a Python script via `child_process.exec()`. The Python script fetches fund data from Morningstar, processes the response, and sends it back to the Node.js server, which then returns the data to the client as JSON.

---

## Project Highlights

- Integration between **Node.js** and **Python**
- How to run Python scripts from a Node.js backend
- Handling API requests and parsing structured data
- Using environment variables for better portability
- A clean, modular architecture suitable for real-world applications

---

## How It Works

1. The client sends a **GET** request to the Express API with an **ISIN** number.
2. The Node.js server calls a Python script (`morningstar/run.py`) using `child_process.exec()`.
3. The Python script fetches fund data from Morningstar and returns it as JSON.
4. The Node.js server sends the processed data back to the client.

## Disclaimer
This project is for educational and portfolio purposes only.
All data belongs to their respective owners.