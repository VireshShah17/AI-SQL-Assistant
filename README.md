# 🤖 AI SQL Assistant

An intelligent SQL assistant powered by AI that helps you interact with your PostgreSQL and MYSQL database through natural language. This application uses advanced language models to understand your queries and generate optimal SQL statements, making database interactions seamless and intuitive.

## 📋 Table of Contents

- [Features](#features)
- [Prerequisites](#prerequisites)
- [Clone the Repository](#clone-the-repository)
- [Setup on Local System](#setup-on-local-system)
- [Environment Variables](#environment-variables)
- [Running the Application](#running-the-application)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

- **Natural Language to SQL**: Converts natural language queries into SQL statements
- **Database Connectivity**: Easy-to-use sidebar for PostgreSQL and MYSQL database configuration
- **AI-Powered Agent**: Leverages LangChain and Groq for intelligent query understanding
- **Interactive UI**: User-friendly Streamlit interface for seamless interaction
- **Secure Credentials Handling**: Password fields and credential management
- **Real-time Feedback**: Live responses and query results
- **Error Handling**: Graceful error handling and user-friendly messages

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+** - [Download Python](https://www.python.org/downloads/)
- **Git** - [Download Git](https://git-scm.com/downloads)
- **pip** - Usually comes with Python
- **PostgreSQL** - [Download PostgreSQL](https://www.postgresql.org/download/) (for database connection)
- **MySQL** - [Download MySQL](https://www.mysql.com/downloads/) (for database connection)

## 🔧 Clone the Repository

```bash
git clone https://github.com/VireshShah17/AI-SQL-Assistant
cd ai-sql-assisstant
```

## 🚀 Setup on Local System

### 1. Create a Virtual Environment

**On macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install all required packages including Streamlit, LangChain, Groq client, and other dependencies.

## 🔐 Environment Variables

After cloning the repository, you need to create an environment file to store your API credentials, including your Groq API key.

### 1. Create a `.env` file

In the root directory of the project, create a file named `.env`:

```bash
touch .env
```

### 2. Add Your Credentials

Open the `.env` file and add your API key:

```
GROQ_API_KEY=your_groq_api_key_here
```

Replace `your_groq_api_key_here` with your actual Groq API key. You can obtain a free API key from [Groq's website](https://console.groq.com).

**Important**: Never commit the `.env` file to version control. It's already listed in `.gitignore`.

## ▶️ Running the Application

Once the setup is complete, run the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your default web browser.

### How to Use

1. **Configure Database Connection**:
   - Open the application in your browser
   - Use the sidebar to enter your PostgreSQL database credentials:
     - Host (default: localhost)
     - Port (default: 5432)
     - Username (default: ai_agent)
     - Password (your database password)
     - Database Name (default: company_db)
   - Click the **"Connect"** button to establish the connection

2. **Ask Natural Language Queries**:
   - Enter your question or request in natural language
   - Example: "Show me all users from New York"

3. **Get AI-Generated SQL**:
   - The AI agent will generate and execute the appropriate SQL query
   - View the results in real-time

4. **Iterate and Refine**:
   - Ask follow-up questions to refine your results
   - The assistant maintains context for better responses

## 🤝 Contributing

We welcome contributions from the community! If you find any issues or have ideas for new features, please feel free to contribute.

### How to Contribute

1. **Fork** the repository on GitHub
2. **Clone** your fork locally:
   ```bash
   git clone https://github.com/your-username/ai-sql-assisstant.git
   ```
3. **Create a new branch** for your feature or bug fix:
   ```bash
   git checkout -b feature/your-feature-name
   ```
4. **Make your changes** and commit them:
   ```bash
   git add .
   git commit -m "Add your meaningful commit message"
   ```
5. **Push** to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```
6. **Create a Pull Request** on the original repository with a clear description of your changes

### Issues

If you encounter any bugs or have suggestions for improvements, please [open an issue](https://github.com/yourusername/ai-sql-assisstant/issues) on GitHub.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

**Happy querying! 🎉**
