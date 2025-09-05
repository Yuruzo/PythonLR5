import re

# Регулярка для проверки URL (http/https + домен + необязательный слеш)
_DOMAIN_URL_RE = re.compile(
    r"""^
        https?://
        (                                     # Группа домена
          [A-Za-z0-9]                         # начало метки
          (?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])? # середина/конец метки
          (?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)*  # дополнительные метки
        )
        /?                                    # необязательный завершающий слеш
        $
    """,
    re.VERBOSE,
)

def is_url_domain(s: str) -> bool:
    return _DOMAIN_URL_RE.match(s) is not None

def get_domain_or_raise(s: str) -> str:
    m = _DOMAIN_URL_RE.match(s)
    if not m:
        raise ValueError("Некорректный аргумент: ожидался URL http(s)://example.com")
    return m.group(1)

# --- Основная часть программы ---
if __name__ == "__main__":
    user_input = input("Введите строку: ")

    if is_url_domain(user_input):
        print("Да, это корректный URL-адрес домена.")
        try:
            domain = get_domain_or_raise(user_input)
            print("Извлечённый домен:", domain)
        except ValueError as e:
            print("Ошибка:", e)
    else:
        print("Нет, это не корректный URL-адрес домена.")
