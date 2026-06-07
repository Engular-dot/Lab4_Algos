import random

class LinkShortener:
    def __init__(self, mn, mx):

        if mn < 1:
            return "Минимальная длина должна быть не менее 1"
        if mx < mn:
            return "Максимальная длина не может быть меньше минимальной"
        self.mn = mn
        self.mx = mx
        self._storage = {} #Код : ссылка
        self._reverse = {} #Ссылка : код

    def _generate_code(self):
        length = random.randint(self.mn, self.mx)
        alphabet = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
        return ''.join(random.choices(alphabet, k=length))

    def add_link(self, long_url):
        if long_url in self._reverse:
            return self._reverse[long_url]
        while True:
            code = self._generate_code()
            if code not in self._storage:
                break

        self._storage[code] = long_url
        self._reverse[long_url] = code
        return code

    def del_link(self,short_code):
        if short_code not in self._storage:
            return None
        else:
            url = self._storage[short_code]
            self._storage.pop(short_code)
            self._reverse.pop(url)
            return short_code, url 

    def get_long_url(self, short_code):
        return self._storage.get(short_code)

    def exists(self, short_code):
        return short_code in self._storage

    def list_all(self):
        for  code, url in self._storage.items():
            print(f"{code} = {url}")

if __name__ == '__main__':
    shortener = LinkShortener(4, 8)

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
    shortener.list_all()

    code1_again = shortener.add_link(url1)
    print(f"\nПовторное добавление '{url1}' вернуло тот же код: {code1_again}")

    deleted = shortener.del_link(code1)
    print(f"\nУдалено по короткому коду: {deleted[0]} = {deleted[1]}")

    print("\nВсе сохранённые ссылки:")
    shortener.list_all()
