select round(
    count(distinct a.customer_id) * 100.0 / count(distinct i.customer_id),
    2
) as follow_up_pct
from (select customer_id, transaction_date as iphone_date
    from transactions where product_name = 'iPhone') as i
left join (select customer_id, transaction_date as airpod_date
    from transactions where product_name = 'AirPods') as a
on i.customer_id = a.customer_id
and a.airpod_date >= i.iphone_date;
