CREATE TABLE Employees (
    EmployeeID INT PRIMARY KEY,
    EmployeeName VARCHAR(50),
    Department VARCHAR(50),
    Salary INT
);

INSERT INTO Employees VALUES
(1, 'Arun', 'IT', 35000),
(2, 'Priya', 'HR', 30000),
(3, 'Kumar', 'Sales', 28000),
(4, 'Divya', 'IT', 45000),
(5, 'Ravi', 'Sales', 32000);

-- Display all employees
SELECT * FROM Employees;

-- Employees from IT department
SELECT * FROM Employees
WHERE Department = 'IT';

-- Highest salary
SELECT MAX(Salary) AS Highest_Salary
FROM Employees;

-- Average salary by department
SELECT Department, AVG(Salary) AS Average_Salary
FROM Employees
GROUP BY Department;

-- Employees earning above 30000
SELECT * FROM Employees
WHERE Salary > 30000;

-- Employee count by department
SELECT Department, COUNT(*) AS Employee_Count
FROM Employees
GROUP BY Department
ORDER BY Employee_Count DESC;
