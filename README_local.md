# 🍽️ Restaurant Name Generator using LangChain & Groq

An AI-powered Restaurant Name Generator built using **LangChain**, **Groq LLM**, and **Streamlit**. The application generates a unique restaurant name based on a selected cuisine and suggests a list of menu items using Large Language Models (LLMs).

---

## 🚀 Features

- Generate creative restaurant names for different cuisines.
- Automatically generate menu items for the restaurant.
- Interactive Streamlit web interface.
- Built using LangChain prompt templates.
- Powered by Groq's Llama 3.3 70B model for fast inference.

---

## 🛠️ Tech Stack

- Python
- LangChain
- Groq API
- Llama 3.3 70B Versatile
- Streamlit
- UV Package Manager

---

## 📂 Project Structure

```
RestaurantNameGenerator/
│── main.py                 # Streamlit application
│── langchain_helper.py     # LangChain logic
│── pyproject.toml          # Project dependencies
│── requirements.txt
│── .gitignore
│── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone <repository-url>
cd RestaurantNameGenerator
```

### Create a virtual environment

```bash
uv venv
```

### Activate the environment

**Windows**

```bash
.venv\Scripts\activate
```

### Install dependencies

```bash
uv sync
```

or

```bash
uv pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit your API key to GitHub.

---

## ▶️ Run the Application

```bash
uv run streamlit run main.py
```

The application will be available at:

```
http://localhost:8501
```

---

## 📸 Demo

1. Select a cuisine.
2. Click Generate.
3. Receive:
   - AI-generated restaurant name
   - AI-generated menu items

---

## 📌 Example

**Cuisine:** Italian

**Restaurant Name**

```
Bella Tavola
```

**Menu**

- Truffle Mushroom Risotto
- Margherita Pizza
- Penne Alfredo
- Bruschetta
- Garlic Bread
- Lasagna
- Tiramisu
- Panna Cotta
- Ravioli
- Minestrone Soup

---

## 📚 Future Improvements

- Support multiple LLM providers (OpenAI, Gemini, Claude).
- Generate restaurant logos using AI.
- Store generation history.
- Export menu as PDF.
- Multi-language support.

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repository and submit a pull request.

---

## 📄 License

This project is intended for educational and learning purposes.

---
