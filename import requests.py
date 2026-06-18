import requests
url = "https://baidu.com"

try:
    response = requests.get(url,timeout=10)
    response.raise_for_status()
    user_data = response.json()
    followers_count=user_data["followers"]
    print(f"Linus Torvalds 的 Github 粉丝数量：{followers_count}")

except requests.exceptions.RequestException as err:
    print(f"请求接口失败：{err}") 