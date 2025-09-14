# Assignment: Build Your Own AI Assistant

## Objective

This assignments is meant to guide you thru building a simple AI assitant using technique called Retrieval-Augmented Generation (RAG). YOU WILL LEARN HOW TO CONNECT A LLM to custom knowledge base, allowing the assitant answer questions based on specific document.

## project overview

you will be working with a starter project that provideds with basic framework for RAG assisntant. the assitant takes a question, searches a database of documents for relevant information, then uses that information as context for the gemini LLM to generate a grounded answer.

The core components you will be working with are:

pdf_to_jsonl.py: extracts text from PDFs and saves it in a structured JSON Line format.

Qdrant_setup.py: uploads your extracted documents into Qdrant, a vector database for semantic search.

rag.py: retrieves relevant chunks from qdrant and uses the gemini model to answer questions.

app.py: A simple gradio web interface so you can ask question with your assitant in a browser.


## core tasks

Follow these steps to setup your project and run AI assistant

### Step1: installation

First, set up your Python environment and install the required packages. Use a virtual environment so it doesnt interfere with other packages.

```
python -m venv venv
source venv/bin/activate or venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```
### Step2: Configuration & API Keys

This project needs API keys to connect to Google's Gemini and the Qdrant database. You will store these securely in a .env file.

1. Create the file if not exist: In the root of your project folder, create a new file named .env
2. Get your Gemini API Key:
    1. Go to https://aistudio.google.com/app/apikey.
    2. Click Create API key and copy your new key.
3. Get your Qdrant Credentials:
    1. Create a free account at https://qdrant.tech/
    2. Create a new, free-tier cluster.  
    3. Your dashboard will provide a cluster URL and an API Key.  You will find your cluster URL on the Dashboard under "Clusters."   You will only be able to copy the API while an API dialog is open.  After you close it, the API will be hidden.
4. Populate your .env file: Open the .env file and add your credentials like this:

```
#.env file 

QDRANT_URL="your qdrant url"
QDRANT_API_KEY="qdrant api key"
GEMINI_API_KEY="your gemini key here"
```
### Step3:  Prepare Your Knowledge Base

This is where you will give your assistant its knowledge

1. Find a PDF: Choose a PDF document you want your assistant to be an good at. It could be a research paper, a chapter from a textbook, or a product manual.
2. Place the PDF: Create a folder named source_docs if not exist in your project directory and place your PDF file inside it.
3. Extract the Text: Run the pdf_to_jsonl.py script to process the PDF. This script reads your PDF, chunks the text, and creates a docs.jsonl file.
```
python pdf_to_jsonl.py
```
4. (Optional) Review and Refine: open the docs.jsonl file. If you see a lot of messy text (like weird characters or broken sentences), you can modify the pdf_to_jsonl.py script (uncomment or add optional cleaning) to improve the cleaning logic and run it again.

### Step4: Populate the Vector Database

Now, you will upload your prepared text chunks into the Qdrant vector database.

Run qdrant_setup.py script. this will embed each text chunk into vector and store it in your qdrant cl;oud cluster.

 ```
 python Qdrant_setup.py
 ```

 ### Step5: Run the Assistant

 All done yay!! Launch the gradio web interface to start using your ai assitant.
 ```
python app.py
 ```

open chrome and navigate to the local url displayed in your terminal usually its localhost:7860. 

### Bonus tasks

1. enhance the gradio UI : Improve the existing user interface in app.py. Some ideas:

    1. Add a component to display the source text chunks that were retrieved from Qdrant to generate the answer.
    2. Implement a "Clear Chat History" button.
    3. Experiment with different themes and layouts to make the interface more visually appealing.

2. OR build a custom front end (recommended!!!)
    1. build a new front end using a web framework like React, vue or simple html/css/js. You will need to create a simple backend API using Flask or fastapi in Python to connect your new front end to the RAG logic.

3. improve the Data Pipeline : Modify the data processing scripts to be more rich.
    1. refactor pdf_tojsonl.py to handle diff file types like .txt, .md etc.
    2. expermient with different text chunking strategies to see how they impact the answer quality.





