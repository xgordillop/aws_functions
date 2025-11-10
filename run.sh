ruff check src tests
mypy src
pytest -q
sam build                  
sam local invoke lambdafunction --event event.json 