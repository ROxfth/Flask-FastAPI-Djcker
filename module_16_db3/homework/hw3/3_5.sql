SELECT DISTINCT B.name
FROM Battles AS B
JOIN Outcomes AS O ON B.name = O.battle
JOIN Ships AS S ON O.ship = S.name
WHERE S.class = 'Kongo';