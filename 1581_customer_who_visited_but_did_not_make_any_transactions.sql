# Write your MySQL query statement below

SELECT Visits.customer_id, COUNT(Visits.visit_id) as count_no_trans From Visits
Left Join Transactions 
On Visits.visit_id = Transactions.visit_id
Where Transactions.visit_id is null
GROUP BY Visits.customer_id