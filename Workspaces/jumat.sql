-- Create table `sales`
CREATE TABLE sales (
    id INT PRIMARY KEY,
    product_name VARCHAR(50),
    category VARCHAR(50),
    price DECIMAL(10, 2),
    quantity INT,
    sale_date DATE
);

-- Insert data into table `sales`
INSERT INTO sales (id, product_name, category, price, quantity, sale_date) VALUES
(1, 'Laptop', 'Electronics', 1000.00, 5, '2024-12-01'),
(2, 'Headphones', 'Electronics', 200.00, 10, '2024-12-02'),
(3, 'Coffee Mug', 'Home', 15.00, 50, '2024-12-03'),
(4, 'Notebook', 'Stationery', 5.00, 100, '2024-12-03'),
(5, 'Smartphone', 'Electronics', 800.00, 8, '2024-12-04'),
(6, 'Pen', 'Stationery', 2.50, 200, '2024-12-04');



UPDATE INTO sales (id, product_name, category, price, quantity, sale_date) VALUES
(1, 'Laptop', 'Electronics', 1000.00, 5, '2024-12-01'),
(2, 'Headphones', 'Electronics', 200.00, 10, '2024-12-02'),
(3, 'Coffee Mug', 'Home', 15.00, 50, '2024-12-03'),
(4, 'Notebook', 'Stationery', 5.00, 100, '2024-12-03'),
(5, 'Smartphone', 'Electronics', 800.00, 8, '2024-12-04')

select * 
from sales

--
alter table sales
add column discount decimal;


--
insert into sales(); -- ini harus mengisi seluruh column

insert into sales values (7, 'Gaming Chair', 'Furniture', 150.00, 1, '2025-05-09', 10);


-- update
update sales
set sale_date = '2025-04-10'

-- filter product yang mengandung kata 'phone'
where product_name like '%phone%'    

-- like(case sensitive)/ilike(case insensitive)
-- %phone%
-- _phone% (_ MEWAKILI SATU KARAKTER,__ MEWAKILI DUA KARAKTER)


-- hapus data sebelum 3 des 2024'
delete from sales
where sale_date < '2024-12-03'


-- total sales per category
-- total sales = price * quantity
select 
	category,
	sum(price*quantity) as total_sales
from sales;
--ERROR:  column "sales.category" must appear in the GROUP BY clause or be used in an aggregate function
--LINE 4:  category,
         ^ 

--SQL state: 42803
--Character: 72

select 
	category,
	sum(price*quantity) as total_sales
from sales
group by category
order by total_sales desc;

-- !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

-- most expensive product in category
-- maka pake agregsi max, lalu group by, lalu 
select
	category,
	product_name,
	max(price)
from sales
group by category, product_name


-- most expensive product in category
-- maka pake agregsi max, lalu group by, lalu 
-- !!!!!!!!!!!!!!!!!!!  B6
select
	category,
	product_name,
	price
from sales
where price in (
	select
		max(price)
	from sales
	group by category
)

-- operator 'ini' -->find match in collection
[]
-- most expensive price per category
select 
	max(price)
from sales
group by category 

-- B7
-- case-when/case-and

select
	product_name,
	price,
	quantity,
	case
		when (price * quantity) > 5000 then 'Higt'
		when (price * quantity) between 1000 and 5000 then 'Medium'
		else 'Low'
	end as sales_class 
from sales;


select * from sales;
