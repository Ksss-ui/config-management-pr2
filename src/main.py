"""Модуль для визуализации графа зависимостей пакетов."""
import argparse
import sys
from pathlib import Path
import yaml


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


def main():
    """Точка входа в приложение."""
    args = parse_args()
    config = load_config(args.config)
    
    print("Параметры, заданные пользователем:")
    for key, value in config.items():
        print(f"{key}={value}")


if __name__ == "__main__":
    main()