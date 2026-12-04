import clickhouse_connect


SQL = """
SELECT order_id, line, title, qty * price AS line_total
FROM shop.order_items
WHERE line_total >= {min_total:UInt64}
ORDER BY line_total DESC, order_id, line
LIMIT 5
"""

min_total = int(input("Минимальная стоимость позиции: "))

client = clickhouse_connect.get_client(
    host="localhost",
    port=8123,
    username="student",
    password="student",
)

result = client.query(SQL, parameters={"min_total": min_total})

print("\nПять самых дорогих подходящих позиций:")
for order_id, line, title, line_total in result.result_rows:
    total = f"{line_total:,}".replace(",", " ")
    print(f"{order_id} · строка {line} · {title} · {total}")

print(f"\nПоказано строк: {len(result.result_rows)}")
client.close()
