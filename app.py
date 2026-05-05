from flask import Flask, render_template

app = Flask(__name__)

# Данные о маркетплейсах — легко редактировать и добавлять новые
MARKETPLACES = [
    {
        "title": "Amazon",
        "description": "Крупнейший маркетплейс в мире. Идеален для старта продаж в США и Европе. Огромная аудитория, мощная логистика FBA.",
        "url": "https://sell.amazon.com",
        "tags": ["США", "Global", "B2C"],
        "color": "#FF9900",
        "icon": "🌐",
    },
    {
        "title": "Wildberries",
        "description": "Лидер российского e-commerce. Бесплатная регистрация, собственный склад и доставка. Подходит для продавцов из РФ и СНГ.",
        "url": "https://seller.wildberries.ru",
        "tags": ["Россия", "B2C", "Одежда"],
        "color": "#CB11AB",
        "icon": "🟣",
    },
    {
        "title": "Ozon",
        "description": "Второй по величине маркетплейс в России. Разные модели работы — FBO, FBS, realFBS. Развитая экосистема для продавцов.",
        "url": "https://seller.ozon.ru",
        "tags": ["Россия", "B2C", "Электроника"],
        "color": "#005BFF",
        "icon": "🔵",
    },
    {
        "title": "AliExpress",
        "description": "Площадка для продажи товаров из Китая по всему миру. Низкий порог входа, миллионы покупателей из 200+ стран.",
        "url": "https://seller.aliexpress.com",
        "tags": ["Китай", "Global", "B2C"],
        "color": "#E62E04",
        "icon": "🔴",
    },
    {
        "title": "Alibaba",
        "description": "Крупнейшая B2B-площадка для оптовых продаж. Производители и поставщики находят покупателей по всему миру.",
        "url": "https://www.alibaba.com",
        "tags": ["Китай", "Global", "B2B"],
        "color": "#FF6A00",
        "icon": "🟠",
    },
    {
        "title": "eBay",
        "description": "Аукционный маркетплейс с глобальной аудиторией. Подходит для уникальных, коллекционных и б/у товаров.",
        "url": "https://www.ebay.com/sell",
        "tags": ["США", "Global", "Аукционы"],
        "color": "#E53238",
        "icon": "🏷️",
    },
    {
        "title": "Etsy",
        "description": "Площадка для хендмейд, винтажа и уникальных товаров. Лояльная аудитория, готовая платить за ручную работу.",
        "url": "https://www.etsy.com/sell",
        "tags": ["США", "Global", "Хендмейд"],
        "color": "#F56400",
        "icon": "🎨",
    },
    {
        "title": "Mercado Libre",
        "description": "Лидер электронной коммерции в Латинской Америке. Покрывает 18 стран, включая Бразилию, Мексику и Аргентину.",
        "url": "https://www.mercadolibre.com",
        "tags": ["Латинская Америка", "B2C"],
        "color": "#FFE600",
        "icon": "🌎",
    },
    {
        "title": "Shopee",
        "description": "Ведущий маркетплейс Юго-Восточной Азии. Работает в 10 странах, включая Индонезию, Вьетнам и Таиланд.",
        "url": "https://shopee.com",
        "tags": ["ЮВА", "B2C", "Мобильный"],
        "color": "#EE4D2D",
        "icon": "🛍️",
    },
    {
        "title": "Rakuten",
        "description": "Крупнейший маркетплейс Японии. Высокий средний чек, платёжеспособная аудитория. Идеален для входа на азиатский рынок.",
        "url": "https://global.rakuten.com",
        "tags": ["Япония", "Азия", "B2C"],
        "color": "#BF0000",
        "icon": "🇯🇵",
    },
]


@app.route("/")
def index():
    return render_template("index.html", marketplaces=MARKETPLACES)


if __name__ == "__main__":
    app.run(debug=True)
