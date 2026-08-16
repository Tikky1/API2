from fastapi.testclient import TestClient
from main import app
import pytest
import random



@pytest.fixture
def test():
    test=TestClient(app)
    return test
    
    
@pytest.fixture
def test_user(test):
    random_name=f"test{random.randint(1,999999)}"
    test_user={"user_name":random_name,"password":"test123"}
    user_response=test.post("/register/",json=test_user)
    assert user_response.status_code==200
    
    user_name=test_user["user_name"]
    test_password=test_user["password"]
    token_response=test.post("/token/",data={"username":user_name,"password":test_password})
    print(token_response.json())
    token=token_response.json()["access_token"]
    return{"Authorization":f"Bearer {token}"}