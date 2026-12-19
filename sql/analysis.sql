create table mutual_funds(
    fund varchar(50),date date, nav decimal(10,2)
);
--2. average NAV for every fund?
select fund,avg(nav) as avg_nav, count(*) as total_days
from mutual_funds
group by fund;
--3.who reached highest NAV?
select fund, max(nav) as highest_nav
from mutual_funds
group by fund
order by highest_nav desc;

--4.who is the best performer?
select fund , min(nav)as start_nav,max(nav) as end_nav
from mutual_funds
where date>= '2020-01-01'
group by fund;