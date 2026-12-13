"""Модуль для визуализации графа зависимостей пакетов."""
import argparse
import sys
from pathlib import Path
import yaml
from src.fetcher import fetch_package_json, get_direct_dependencies


def parse_args():
    """Парсит аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Инструмент визуализации графа зависимостей"
    )
    parser.add_argument(
        "--config",
        required=True,
        help="Путь к YAML файлу конфигурации"
    )
    return parser.parse_args()


def validate_config(config: dict) -> bool:
    """Проверяет наличие обязательных полей в конфигурации."""
    required_keys = [
        "package_name",
        "repo_url",
        "test_mode",
        "output_file",
        "ascii_mode",
        "filter_packages"
    ]
    for key in required_keys:
        if key not in config:
            print(f"Ошибка: В конфигурации отсутствует ключ '{key}'")
            return False
    return True


def load_config(file_path: str) -> dict:
    """Загружает и валидирует YAML конфигурацию."""
    path = Path(file_path)
    if not path.exists():
        print(f"Ошибка: Файл конфигурации {file_path} не найден.")
        sys.exit(1)

    try:
        with open(path, "r", encoding="utf-8") as file:
            config = yaml.safe_load(file)
    except yaml.YAMLError:
        print("Ошибка: Неверный формат YAML файла.")
        sys.exit(1)

    if not isinstance(config, dict):
        print("Ошибка: Конфигурация должна быть словарем.")
        sys.exit(1)

    if not validate_config(config):
        sys.exit(1)

    return config


def process_data(config: dict):
    """Собирает данные о зависимостях и выводит их."""
    repo_url = config["repo_url"]
    package_data = fetch_package_json(repo_url)
    dependencies = get_direct_dependencies(package_data)

    print(f"\nПрямые зависимости пакета {config['package_name']}:")
    if not dependencies:
        print("Зависимости не найдены.")
        return

    for dep_name, version in dependencies.items():
        print(f"- {dep_name} ({version})")


def main():
    """Точка входа в приложение."""
    args = parse_args()
    config = load_config(args.config)
    process_data(config)


if __name__ == "__main__":
    main()