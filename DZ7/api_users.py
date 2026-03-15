import requests

url = "https://jsonplaceholder.typicode.com/users"

print("Пробую получить данные с сайта...")
response = requests.get(url)

if response.status_code == 200:
    users = response.json()
    print("Запрос прошел нормально")
    print()

    for user in users:
        print("Имя:", user["name"])
        print("Email:", user["email"])
        print("-" * 25)
else:
    print("Не получилось сделать запрос")
    print("Код ответа:", response.status_code)
