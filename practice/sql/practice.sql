CREATE TABLE category (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE product (
    id SERIAL PRIMARY KEY,
    sku VARCHAR(40) UNIQUE NOT NULL,
    name VARCHAR(150) NOT NULL,
    category_id INT REFERENCES category(id),
    unit_price NUMERIC(10,2) NOT NULL,
    quantity INT NOT NULL DEFAULT 0,
    reorder_level INT NOT NULL DEFAULT 10
);
INSERT INTO category (name) VALUES
('Stationery'), ('Tools'), ('Electronics'), ('Furniture');

INSERT INTO product (sku, name, category_id, unit_price, quantity, reorder_level) VALUES
('PEN-1', 'Pen', 1, 10.00, 5, 10),
('BOOK-1', 'Notebook', 1, 60.00, 40, 15),
('HAM-1', 'Hammer', 2, 300.00, 2, 5),
('SAW-1', 'Saw', 2, 450.00, 12, 5),
('CAB-1', 'USB Cable', 3, 120.00, 25, 10),
('MOU-1', 'Mouse', 3, 550.00, 3, 5),
('KEY-1', 'Keyboard', 3, 800.00, 8, 5),
('TAP-1', 'Tape', NULL, 35.00, 18, 10);
select * from product;
select name,unit_price from product 
where unit_price>100 order by unit_price desc limit 3;
select count(*),sum(quantity),round(avg(unit_price),2) from product;
select category_id,sum(quantity) as units from product
group by category_id having sum(quantity)>20;
select p.name,c.name as category from product p
join category c on c.id=p.category_id;
SELECT p.name, c.name AS category FROM product p
LEFT JOIN category c ON c.id = p.category_id;
update product set quantity=quantity+10 where sku='PEN-1';
begin;
delete from product;
rollback;
drop table product;
select * from product where category_id=2;
select count(*) from product;
select category_id,count(*) from product 
group by category_id;
select category_id,sum(quantity) from product 
group by category_id;
select category_id from product
group by category_id
having count(*)>2;
select p.name,c.name from category c
right join product p on p.category_id=c.id;
select c.name from product p
right join category c on c.id=p.category_id
group by c.name
having count(p.category_id)=0;
select name,unit_price from product
where unit_price>(select avg(unit_price) from product);
select distinct on (category_id) category_id,name,unit_price from product
where category_id is not null
order by category_id,unit_price desc;
update product 
set unit_price=unit_price*1.10
where category_id=(select id from category where name='Tools');

create table supplier(
	id serial primary key,
	name varchar(20) not null
);

alter table product
add column supplier_id int references supplier(id);
INSERT INTO supplier (name) VALUES
('Apex Supplies'),
('BuildRight Tools'),
('TechHub Distributors');
select * from product;
update product set supplier_id=1 where category_id=1;
update product set supplier_id=2 where category_id=2;
update product set supplier_id=3 where category_id=3;
select p.name as product,s.name as supplier
from product p
left join supplier s on s.id=p.supplier_id;