"""Модуль для получения и анализа зависимостей из package.json."""
import json
import urllib.request
import urllib.error


def build_raw_url(repo_url: str) -> str:
    """Преобразует URL репозитория GitHub в URL сырого файла package.json."""
    clean_url = repo_url.rstrip("/")
    if "github.com" in clean_url:
        return f"{clean_url}/raw/master/package.json"
    return f"{clean_url}/raw/master/package.json"


def fetch_package_json(repo_url: str) -> dict:
    """Скачивает и парсит package.json из репозитория."""
    url = build_raw_url(repo_url)
    try:
        req = urllib.request.Request(
            url, headers={'User-Agent': 'Mozilla/5.0'}
        )
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode('utf-8'))
            return data
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print(f"Ошибка: package.json не найден по адресу {url}")
        else:
            print(f"Ошибка сети: HTTP {e.code}")
        raise SystemExit(1)
    except urllib.error.URLError:
        print(f"Ошибка: Не удалось подключиться к {url}")
        raise SystemExit(1)
    except json.JSONDecodeError:
        print("Ошибка: Файл package.json содержит неверный JSON.")
        raise SystemExit(1)


def get_direct_dependencies(package_data: dict) -> dict:
    """Извлекает словарь прямых зависимостей."""
    return package_data.get("dependencies", {})