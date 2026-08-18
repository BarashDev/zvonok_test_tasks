-- Основной вариант: выбирает статьи, для которых не существует комментариев.
SELECT a.*
FROM article AS a
WHERE NOT EXISTS (
    SELECT 1
    FROM comment AS c
    WHERE c.article_id = a.id
);

-- Альтернативный вариант: у статей без комментариев поля comment равны NULL.
SELECT a.*
FROM article AS a
LEFT JOIN comment AS c
    ON c.article_id = a.id
WHERE c.id IS NULL;
