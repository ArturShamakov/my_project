def total_revenue(purchases: list[dict]) -> float:
    revenue = 0
    for i in range(len(purchases)):
        revenue += purchases[i].get('price',0)*purchases[i].get('quantity',0)
    return round(revenue,1)


def items_by_category(purchases: list[dict]) -> dict:
    categories = {}
    for i in range(len(purchases)):
        if purchases[i].get('category') in categories:
            categories[purchases[i].get('category')].append(purchases[i].get('item'))
        else:
            categories[purchases[i].get('category')] = [purchases[i].get('item')]
    return categories


def expensive_purchases(purchases: list[dict], min_price: float) -> list:
    expensive_list = []
    for i in range(len(purchases)):
        for key, value in purchases[i].items():
            if key == 'price' and value > min_price:
                expensive_list.append(purchases[i])
    return expensive_list

def average_price_by_category(purchases: list[dict]) -> dict:
    total = {}
    count = {}
    for item in purchases:
        category = item["category"]
        price = item["price"]
        total[category] = total.get(category, 0) + price
        count[category] = count.get(category, 0) + 1
    average_prices = {}
    for category in total:
        average_prices[category] = total[category] / count[category]
    return average_prices

def most_frequent_category(purchases: list[dict]) -> str:
    count = {}
    for item in purchases:
        category = item["category"]
        count[category] = count.get(category, 0) + 1
    return max(count, key= lambda category: count[category])

purchases = [
    {"item": "apple", "category": "fruit", "price": 1.2, "quantity": 10},
    {"item": "banana", "category": "fruit", "price": 0.5, "quantity": 5},
    {"item": "milk", "category": "dairy", "price": 1.5, "quantity": 2},
    {"item": "bread", "category": "bakery", "price": 2.0, "quantity": 3},
]
min_price = float(input())

print(f'Общая выручка: {total_revenue(purchases)}')
print(f'Товары по категориям: {items_by_category(purchases)}')
print(f'Покупки дороже {min_price}: {expensive_purchases(purchases, min_price=0)}')
print(f'Средняя цена по категориям: {average_price_by_category(purchases)}')
print(f'Категория с наибольшим количеством проданных товаров: {most_frequent_category(purchases)}')