"""
Скрипт для проверки валидности email-доменов через MX-записи
"""

import dns.resolver
import re
from typing import List, Dict


def validate_email_format(email: str) -> bool:
    """Проверка базового формата email"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def check_domain_mx(domain: str) -> Dict[str, str]:
    """Проверка MX-записей домена"""
    try:
        mx_records = dns.resolver.resolve(domain, 'MX')
        if mx_records:
            return {
                'status': 'валиден',
                'mx_count': len(mx_records),
                'mx_servers': [str(r.exchange) for r in mx_records]
            }
    except dns.resolver.NXDOMAIN:
        return {'status': 'домен отсутствует', 'error': 'NXDOMAIN'}
    except dns.resolver.NoAnswer:
        return {'status': 'MX-записи отсутствуют или некорректны', 'error': 'NoAnswer'}
    except dns.resolver.Timeout:
        return {'status': 'MX-записи отсутствуют или некорректны', 'error': 'Timeout'}
    except Exception as e:
        return {'status': 'MX-записи отсутствуют или некорректны', 'error': str(e)}


def validate_emails(emails: List[str]) -> None:
    """Валидация списка email-адресов"""
    print(f"\n{'=' * 80}")
    print(f"Проверка {len(emails)} email-адресов")
    print(f"{'=' * 80}\n")

    for i, email in enumerate(emails, 1):
        email = email.strip()

        if not email:
            continue

        print(f"[{i}] {email}")

        # Проверка формата
        if not validate_email_format(email):
            print(f"    Некорректный формат email\n")
            continue

        # Извлечение домена
        domain = email.split('@')[1]

        # Проверка MX-записей
        result = check_domain_mx(domain)

        if result['status'] == 'валиден':
            print(f"     Домен валиден")
            print(f"     MX-серверов: {result['mx_count']}")
            print(f"     Серверы: {', '.join(result['mx_servers'][:3])}")
        elif result['status'] == 'домен отсутствует':
            print(f"     Домен отсутствует")
        else:
            print(f"     MX-записи отсутствуют или некорректны")
            if 'error' in result:
                print(f"    ℹ️  Ошибка: {result['error']}")

        print()


def main():
    """Основная функция"""
    emails = [
        "test@gmail.com",
        "user@yahoo.com",
        "invalid@nonexistentdomain12345.com",
        "admin@example.com",
        "contact@microsoft.com",
    ]

    # Можно также читать из файла:
    # with open('emails.txt', 'r') as f:
    #     emails = [line.strip() for line in f if line.strip()]

    validate_emails(emails)

    print(f"{'=' * 80}")
    print("Проверка завершена")
    print(f"{'=' * 80}\n")


if __name__ == "__main__":
    main()