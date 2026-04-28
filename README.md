Tableau Custom AI Insight Generator
📌 Project Overview
This project is a custom Tableau Dashboard Extension built using Vanilla JavaScript and a Python/Flask backend. It bridges the gap between visual analytics and Generative AI by extracting live cross-tab data from a Tableau dashboard and passing it to the OpenAI (ChatGPT) API to generate dynamic, human-readable business insights.
🛠️ Technology Stack
Front-End: HTML, CSS, Vanilla JavaScript.
API Framework: Tableau Extensions API (tableau.extensions.1.latest.js).
Back-End Middleware: Python 3, Flask, CORS.
Generative AI: OpenAI API (gpt-3.5-turbo).
🧠 How It Works (Architecture)
Data Extraction (JS): The JavaScript extension utilizes the Tableau API to asynchronously target specific worksheets on the dashboard and extract the aggregated summary data.
JSON Parsing: The raw Tableau data arrays are parsed and transformed into a structured JSON payload via a nested iteration loop.
HTTP POST Request: The JS front-end utilizes the fetch() API to securely send the JSON payload to the local Python Flask server.
Prompt Engineering (Python): The Flask middleware receives the data, injects it into a predefined business persona prompt, and securely calls the OpenAI API.
UI Update: The generated text insight is returned to the JavaScript client and dynamically rendered onto the Tableau dashboard UI.
🚀 Future Enhancements
Implement Tableau's Mark Selection Event Listener to allow dynamic analysis of multiple charts based on user clicks.
Upgrade Python middleware to utilize LangChain for querying underlying SQL databases directly, bypassing Tableau's summary data limits.