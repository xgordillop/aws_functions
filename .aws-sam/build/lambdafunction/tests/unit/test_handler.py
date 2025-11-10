import json
from src.lambda_function.handler import handler

def test_handler_default():
    res = handler({}, None)
    assert res["statusCode"] == 200
    body = json.loads(res["body"])
    assert body["hello"] == "world"

def test_handler_with_name():
    res = handler({"name": "Xavier"}, None)
    body = json.loads(res["body"])
    assert body["hello"] == "Xavier"
