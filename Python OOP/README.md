# Simple Math Microservice

## Features
- API for pow, fibonacci, and factorial
- SQLite persistence for all API requests
- CLI for quick operations

## Usage
1. Set up a Virtual Environment
	a. cd math-microservice
	b. python -m venv venv    # Create virtual environment
	c. source venv/bin/activate    # On Windows: venv\Scripts\activate

2. Install dependencies
	a. pip install -r requirements.txt
		 - this will install:
			- fastapi - the web framework
			- uvicorn - the server
			- pydantic - data validation

3. Run the FastAPI Web Server
	uvicorn app:app --reload

4. Try the API in Browser
	Open your browser and go to:
	http://127.0.0.1:8000/docs

	Try:	a. POST /operation/
		b. Select operation: "pow", "fibonacci", or "factorial"
		c. Fill in the inputs and click Execute

	- Example JSON Input
		{
  		 "operation": "pow",
  		 "a": 2,
  		 "b": 3
		}

	- Try the CLI
		python cli.py pow 2 3           # Output: 8
		python cli.py fibonacci 10      # Output: 55
		python cli.py factorial 5       # Output: 120

5. Check the SQLite Database
	To view its contents: a. sqlite3 db.sqlite
			      b. SELECT * FROM operations;

6. Run Docker script
	python docker.py
