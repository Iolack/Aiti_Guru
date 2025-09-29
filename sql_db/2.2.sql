SELECT 
    c1.category_id,
    c1.title AS ParentCategoryTitle,
    COUNT(c2.category_id) AS ChildCount
FROM 
    Categories c1
LEFT JOIN 
    Categories c2 ON c1.category_id = c2.parent_id
WHERE 
    c1.parent_id IS NULL -- выбираем только корневые категории
GROUP BY 
    c1.category_id, c1.title
ORDER BY 
    c1.category_id;