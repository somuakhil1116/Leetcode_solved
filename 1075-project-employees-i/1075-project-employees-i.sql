SELECT
    project.project_id,
    ROUND(AVG(e.experience_years), 2) AS average_years
FROM Project project
JOIN Employee e
ON project.employee_id = e.employee_id
GROUP BY project.project_id;