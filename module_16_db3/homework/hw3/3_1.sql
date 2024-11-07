SELECT DISTINCT maker, speed
FROM Product AS P
JOIN Laptop AS L ON P.model = L.model
WHERE L.hd >= 10 AND P.type = 'Laptop';