import pytest
import random


def test_ping(test):
    response=test.get("/ping/")
    assert response.status_code==200
    assert response.json()=={"message":"pong"}
    
    
def test_post_get(test,test_user):
    test_task={"title":"Test1", "done":False, "priority":2}
    task_response=test.post("/tasks/",json=test_task,headers=test_user)
    assert task_response.status_code==201
    
    task_id=task_response.json()["id"]
    get_response=test.get(f"/tasks/{task_id}",headers=test_user)
    
    assert get_response.status_code==200
    assert get_response.json()["title"]=="Test1"
    
def test_id(test,test_user):
    id_response=test.get("/tasks/99999",headers=test_user)
    assert id_response.status_code==404
    
    
def test_title(test,test_user):
    test_task={"title":"test", "done":False, "priority":2}
    task_response=test.post("/tasks/",json=test_task,headers=test_user)
    assert task_response.status_code==201
    
    test_task2={"title":"test", "done":True, "priority":2}
    task_response2=test.post("/tasks/",json=test_task2,headers=test_user)
    assert task_response2.status_code==409
    
def test_token(test):
    test_task={"title":"test15", "done":False, "priority":2}
    task_response=test.post("/tasks/",json=test_task)
    assert task_response.status_code==401
    
    
@pytest.mark.parametrize("gecersiz_veri",[
    {"title":215,"done":51,"priority":"1aw51"},
    {"done":True,"priority":2},
])
def test_body(test,test_user,gecersiz_veri):
    task_response=test.post("/tasks/",json=gecersiz_veri,headers=test_user)
    assert task_response.status_code==422
    
def test_auth(test,test_user):
    id_response=test.get("/tasks/9",headers=test_user)
    assert id_response.status_code==404


def test_delete(test,test_user):
    test_task={"title":"test_delete", "done":False, "priority":2}
    task_response=test.post("/tasks/",json=test_task,headers=test_user)
    assert task_response.status_code==201
    
    task_id=task_response.json()["id"]
    
    random_name=f"test{random.randint(1,999999)}"
    test_user2={"user_name":random_name,"password":"test123"}
    user_response2=test.post("/register/",json=test_user2)
    assert user_response2.status_code==200
    

    token_response=test.post("/token",data={"username":test_user2["user_name"],"password":test_user2["password"]})
    
    token=token_response.json()["access_token"]
    test_user2_header={"Authorization": f"Bearer {token}"}
    
    id_response=test.delete(f"/tasks/{task_id}",headers=test_user2_header)
    assert id_response.status_code==404