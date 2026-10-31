select t.store_id, sum(m.payout_amount) as payout_total
from transactions t
join models m on t.model_id = m.model_id
group by t.store_id
order by payout_total desc;
