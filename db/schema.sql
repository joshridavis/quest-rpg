DROP TABLE IF EXISTS heroes;

CREATE TABLE heroes (
    id int PRIMARY KEY,
    name varchar(255) UNIQUE NOT NULL,
    [hero_class] nvarchar (255) NOT NULL CHECK([hero_class] IN ('Warrior', 'Mage', 'Rogue')),
    level int DEFAULT 1 NOT NULL,
    max_hp int DEFAULT 1 NOT NULL,
    attack int DEFAULT 1 NOT NULL,
    defense int DEFAULT 1 NOT NULL
);