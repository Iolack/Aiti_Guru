SELECT 
    c.name AS "Наименование клиента",
    SUM(p.price * oi.quantity) AS "Сумма"
FROM 
    Clients c
INNER JOIN 
    Orders o ON c.client_id = o.client_id
INNER JOIN 
    OrderItems oi ON o.order_id = oi.order_id
INNER JOIN 
    Products p ON oi.product_id = p.product_id
GROUP BY 
    c.name
ORDER BY 
    "Сумма" DESC;