-- coalesce() function to return the first non-null argument
select coalesce(
    (select max(salary)
        from employee
        where salary < (select max(salary) from employee)),
    null
) as "second_highest_salary";
