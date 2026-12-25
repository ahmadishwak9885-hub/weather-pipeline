CREATE TABLE cities (
  city_id NUMBER PRIMARY KEY,
  city_name VARCHAR2(50) NOT NULL,
  latitude NUMBER(8,4),
  longitude NUMBER(8,4)
);
INSERT INTO cities VALUES (1,'Bengaluru',12.9716,77.5946);
INSERT INTO cities VALUES (2,'Hyderabad',17.3850,78.4867);
INSERT INTO cities VALUES (3,'Chennai',13.0827,80.2707);
COMMIT;

SELECT city_name, latitude, RANK() OVER (ORDER BY latitude DESC) AS north_rank FROM cities;
