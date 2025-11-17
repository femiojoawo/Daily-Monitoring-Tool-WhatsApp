# Daily Monitoring Tool – WhatsApp News Aggregator

#### Video Demo: [https://youtu.be/dW9ghYGXh30](#)

#### Description

This project is an automated tech news monitoring tool designed to send the latest IT news directly to WhatsApp. It combines web scraping, data processing, and API integration. The application retrieves the 5 most recent articles from [developpez.com](#), processes them to extract essential information (title, link, date/time), and automatically sends them via WhatsApp using the Green-API.

## Concept and Motivation

I wanted to create a project combining several technologies and concepts: web scraping with BeautifulSoup4, HTTP requests with the `requests` library, and external API integration. The goal was to develop a practical tool that automates the collection of tech news and distributes it in a non-intrusive manner, directly on a popular communication platform like WhatsApp. This tool enables users to stay informed without needing to regularly visit news websites.

## Project Files

### `project.py`
The main file contains all project logic. It is organized into several modular functions:
- **`is_online()`** : Verifies network connectivity by making a GET request to developpez.com and returns a tuple containing the HTTP response and status code.
- **`get_list_of_articles(response)`** : Uses BeautifulSoup to parse the HTML content of the page and retrieves the 5 most recent articles from the div with class `colonneActu`.
- **`get_list_dict_art(list_articles)`** : Transforms each HTML article into a dictionary containing three essential keys: `des_art` (description/title), `link_art` (article URL), and `hour_art` (timestamp).
- **`send_text_to_whatsapp(list_dict)`** : Loops through each article and sends a formatted message via the Green-API. Each message contains the title, time, and clickable link.
- **`main()`** : Orchestrates the flow: checks connection, retrieves articles, processes them, and sends them.

### `test_project.py`
Unit test file using pytest to validate each function:
- **`test_is_online()`** : Verifies that the function returns a tuple with a valid HTTP response and an integer status code.
- **`test_get_list_of_articles()`** : Confirms that exactly 5 articles are retrieved and tests error handling (TypeError if no argument).
- **`test_get_list_dict_art()`** : Validates article transformation and ensures each link starts with http(s).
- **`test_send_text_to_whatsapp()`** : Tests robustness by verifying that a TypeError is raised if no argument is provided.

## Design Choices

**Separation of concerns** : Each function has a single responsibility. This facilitates unit testing, maintenance, and future modifications.

**Connection verification loop** : The `main()` function includes a control loop that ensures the site is accessible before proceeding with scraping. This is an important resilience measure to avoid errors due to unstable connections.

**DateTime format conversion** : The ISO format timestamp (`2025-11-13T10:30:00`) is converted to a readable format (`2025-11-13--10:30:00`). While somewhat arbitrary, this format is intentionally chosen to improve readability in WhatsApp messages.

**Systematic testing** : The test suite ensures that each function behaves correctly and handles error cases.

## Installation and Usage

### Prerequisites
```bash
pip install requests beautifulsoup4 pytest
```

### Execution
```bash
python project.py
```

### Tests
```bash
pytest test_project.py -v
```

## Limitations and Future Improvements

Currently, the project sends all messages to a single number. A future version could include a user database, a category filtering system, or a GUI to manage subscription preferences.

---

*November 2025*






