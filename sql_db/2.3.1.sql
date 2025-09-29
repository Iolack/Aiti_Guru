CREATE VIEW TopFiveMostPopularProducts AS
SELECT
    p.name AS "Наименование товара",
    root_cat.title AS "Категория 1-го уровня",
    SUM(oi.quantity) AS "Общее количество проданных штук"
FROM
    Products p
JOIN
    OrderItems oi ON p.product_id = oi.product_id
JOIN
    Orders o ON oi.order_id = o.order_id
JOIN
    Categories c ON p.category_id = c.category_id
LEFT JOIN
    Categories root_cat ON c.parent_id = root_cat.category_id OR (c.parent_id IS NULL AND c.category_id = root_cat.category_id)
WHERE
    o.created_at >= DATE_TRUNC('month', CURRENT_DATE - INTERVAL '1 month')
GROUP BY
    p.name, root_cat.title
ORDER BY
    SUM(oi.quantity) DESC
LIMIT 5;