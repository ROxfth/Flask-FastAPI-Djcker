SELECT DISTINCT maker
FROM Product AS P
JOIN PC AS pc ON P.model = pc.model
WHERE pc.speed >= 450 AND P.type = 'PC';