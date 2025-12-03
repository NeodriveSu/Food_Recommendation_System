import requests
import json

# 测试登录
url = "http://localhost:8000/api/login"
data = {
    "username": "iiiiii",
    "password": "000000"
}

print("发送登录请求...")
print(f"URL: {url}")
print(f"数据: {data}")

try:
    response = requests.post(url, json=data)
    print(f"\n响应状态码: {response.status_code}")
    print(f"响应内容: {response.text}")
    
    if response.status_code == 200:
        print("\n✅ 登录成功！")
        print(f"Token: {response.json()['token'][:50]}...")
    else:
        print("\n❌ 登录失败！")
        
except Exception as e:
    print(f"\n❌ 请求失败: {e}")
