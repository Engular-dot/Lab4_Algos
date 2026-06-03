import random
import string

class LinkShortener:
    def __init__(self, min_length: int = 4, max_length: int = 10):

        if min_length < 1:
            raise ValueError("Минимальная длина должна быть не менее 1")
        if max_length < min_length:
            raise ValueError("Максимальная длина не может быть меньше минимальной")
        self.min_length = min_length
        self.max_length = max_length
        self._storage = {}       
        self._reverse = {}  

    def _generate_code(self) -> str:
        length = random.randint(self.min_length, self.max_length)
        alphabet = string.ascii_letters + string.digits
        return ''.join(random.choices(alphabet, k=length))

    def add_link(self, long_url: str) -> str:
        if long_url in self._reverse:
            return self._reverse[long_url]
        while True:
            code = self._generate_code()
            if code not in self._storage:
                break

        self._storage[code] = long_url
        self._reverse[long_url] = code
        return code

    def get_long_url(self, short_code: str) -> str | None:
        return self._storage.get(short_code)

    def exists(self, short_code: str) -> bool:
        return short_code in self._storage

    def list_all(self) -> dict:
        return self._storage.copy()


if __name__ == '__main__':
    shortener = LinkShortener(min_length=4, max_length=8)

    url1 = "https://example.com/articles/python-basics"
    url2 = "https://example.com/articles/python-advanced"
    code1 = shortener.add_link(url1)
    code2 = shortener.add_link(url2)

    print(f"Короткий код для '{url1}': {code1}")
    print(f"Короткий код для '{url2}': {code2}")

    print(f"Существует код '{code1}'? {shortener.exists(code1)}")
    print(f"Существует код 'notexist'? {shortener.exists('notexist')}")

    original = shortener.get_long_url(code1)
    print(f"По коду '{code1}' получена ссылка: {original}")

    print("\nВсе сохранённые ссылки:")
    for code, url in shortener.list_all().items():
        print(f"  {code} -> {url}")

    code1_again = shortener.add_link(url1)
    print(f"\nПовторное добавление '{url1}' вернуло тот же код: {code1_again}")
