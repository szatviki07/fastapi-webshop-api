\# FastAPI Webshop REST API



\## Overview

This project is a RESTful backend API built with \*\*FastAPI\*\* for managing users and shopping baskets.



It was developed as a university backend assignment with a strong focus on clean architecture and proper HTTP handling.



\## Features

\- User creation

\- Shopping basket creation

\- Add / update / delete items

\- Calculate basket total price

\- Token-based request validation

\- JSON-based data persistence

\- Proper HTTP status code handling

\- Exception handling using HTTPException



\## Installation



1. Clone the repository



git clone https://github.com/szatviki07/fastapi-webshop-api.git

cd fastapi-webshop-api



2\. Create a virtual environment



python -m venv venv



3\. Activate the virtual environment



venv\\Scripts\\activate



4\. Install dependencies



pip install -r requirements.txt



5\. Run the application



uvicorn app.main:app --port 9000

