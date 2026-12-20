SELECT employee.name, b.bonus FROM Employee employee
LEFT JOIN Bonus b 
ON employee.empId = b.empId
WHERE b.bonus < 1000
OR b.bonus IS NULL;