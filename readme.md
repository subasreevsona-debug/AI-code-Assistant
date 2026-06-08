# Industry-Oriented Generative AI Code Assistant Using Prompt Engineering

## Overview

This project is a Generative AI-powered Code Assistant developed using Streamlit, LangChain, Ollama, and the Llama 3.2 model. The application helps developers generate code, explain code, detect bugs, and optimize existing programs through prompt engineering techniques.

## Objectives

* Generate code from natural language prompts.
* Explain code in simple language.
* Detect and fix programming errors.
* Optimize code for better performance and readability.
* Demonstrate the use of prompt engineering in AI applications.

## Technologies Used

* Python
* Streamlit
* LangChain
* Ollama
* Llama 3.2

## Features

* Code Generator
* Code Explainer
* Bug Fixer
* Code Optimizer
* Chat History
* Clear History Option
* User-Friendly Interface

## Installation

1. Clone or download the project.
2. Install dependencies:

pip install -r requirements.txt

3. Ensure Ollama is installed and the Llama 3.2 model is available:

ollama run llama3.2

4. Start the application:

streamlit run app.py

## Working

The user enters a prompt and selects a mode. The application sends the prompt to the Llama 3.2 model through Ollama. The generated response is displayed in the Streamlit interface.

## Future Enhancements

* Support for multiple AI models
* Code execution inside the application
* PDF and document analysis
* Download generated code
* Syntax highlighting for multiple languages

## Author

Subasree
