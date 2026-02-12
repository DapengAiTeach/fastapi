from fastapi.testclient import TestClient

from ch03.hello import app

# 创建测试客户端
client = TestClient(app)


def test_api_hi():
    """测试/hi接口"""
    response = client.get("/hi")
    assert response.status_code == 200
    assert response.json() == "Hello? World?"

def test_api_hi2():
    """测试/hi/{who}接口"""
    response = client.get("/hi/张三")
    assert response.status_code == 200
    assert response.json() == "Hello? 张三?"

def test_api_hi3():
    """测试/hi3接口"""
    response = client.get("/hi3?who=张三")
    assert response.status_code == 200
    assert response.json() == "Hello? 张三?"

def test_api_hi4():
    """测试/hi4接口"""
    response = client.post("/hi4", json={"who": "张三"})
    assert response.status_code == 200
    assert response.json() == "Hello? 张三?"

def test_api_hi5():
    """测试/hi5接口"""
    response = client.get("/hi5", headers={"who": "zhangsan"})
    assert response.status_code == 200
    assert response.json() == "Hello? zhangsan?"

def test_api_agent():
    """测试/agent接口"""
    headers={"user-agent": "HTTPie/3.2.4"}
    response = client.get("/agent", headers=headers)
    assert response.status_code == 200
    assert response.json() == "HTTPie/3.2.4"