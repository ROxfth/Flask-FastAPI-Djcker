SELECT S.name
FROM Ships AS S
INNER JOIN Classes AS C ON C.class = S.name
UNION
SELECT O.ship
FROM Outcomes AS O
INNER JOIN Classes AS C ON C.class = O.ship