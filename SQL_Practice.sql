Question 1:
1)SELECT ProductName,Price,Rating FROM Products WHERE Category IN ("Electronics","Fashion") AND (Price BETWEEN  3000 AND 60000) AND rating > 4.2 AND Stock>0 ORDER BY rating DESC;
2)SELECT * FROM Products WHERE Stock > 0 AND Category <> 'Furniture' ORDER BY Price DESC LIMIT 3;
3)SELECT MIN(Price) AS MinPrice, MAX(Price) AS MaxPrice, AVG(Price) AS AvgPrice, SUM(Stock) AS TotalStock FROM Products WHERE Category = 'Electronics' AND Discount IS NOT NULL;
4)SELECT * FROM Products WHERE (ProductName LIKE 'S%' OR ProductName LIKE '%Laptop') AND Stock > 0;
5)UPDATE Products SET Price = Price * 1.10 WHERE Category = 'Electronics' AND Rating > 4.4 AND (Discount IS NULL OR Discount < 10);
6)DELETE FROM Products WHERE Stock = 0 OR (Rating < 4.0 AND Price < 1500);

Question 2:
1)SELECT * FROM Patients WHERE Age BETWEEN 25 AND 60 AND Disease IN ('Diabetes', 'Asthma') AND Status = 'Pending' AND DischargeDate IS NULL;
2)SELECT PatientName AS Patient, BillAmount AS Outstanding_Amount FROM Patients WHERE Status = 'Pending' ORDER BY BillAmount DESC LIMIT 3;
3)SELECT SUM(BillAmount) AS TotalPendingBill, AVG(BillAmount) AS AvgPendingBill, MAX(BillAmount) AS HighestPendingBill, COUNT(*) AS PendingPatientCount FROM Patients WHERE Status = 'Pending' AND DischargeDate IS NULL;
4)SELECT * FROM Patients WHERE PatientName LIKE '_a%' AND Disease NOT IN ('Fever', 'Asthma') ORDER BY Age DESC;
5)UPDATE Patients SET BillAmount = BillAmount * 0.85 WHERE Age >= 60 AND Status = 'Pending' AND DischargeDate IS NULL;
6)INSERT INTO Patients (PatientID, PatientName, Age, Disease, BillAmount, Status, DischargeDate) VALUES (211, 'Nandhini', 42, 'Diabetes', 32000, 'Pending', NULL); SELECT * FROM Patients WHERE Status = 'Pending' ORDER BY BillAmount DESC;

Question 3:
1)SELECT * FROM FoodOrders WHERE Amount BETWEEN 500 AND 1500 AND Status = 'Delivered' AND Rating >= 4.5 AND Restaurant <> 'Burger King';
2)SELECT CustomerName, Restaurant, (Amount + DeliveryFee) AS Total_Payable FROM FoodOrders WHERE Status = 'Delivered' ORDER BY Total_Payable DESC LIMIT 3;
3)SELECT SUM(Amount + DeliveryFee) AS TotalRevenue, AVG(Amount) AS AvgOrderAmount, MAX(Amount) AS MaxOrderAmount, COUNT(*) AS DeliveredOrdersCount FROM FoodOrders WHERE Status = 'Delivered' AND Restaurant IN ('Pizza Hub', 'Spice Kitchen');
4)SELECT * FROM FoodOrders WHERE (Restaurant LIKE 'P%' OR Restaurant LIKE '%Kitchen') AND Rating IS NOT NULL AND DeliveryFee > 30 ORDER BY Rating DESC, Amount ASC;
5)UPDATE FoodOrders SET DeliveryFee = 0 WHERE Status = 'Delivered' AND Amount > 1000 AND Rating > 4.5;
6)DELETE FROM FoodOrders WHERE Status = 'Cancelled' AND Rating IS NULL AND Amount < 1000;
 
Question 4:
1)SELECT * FROM MovieBookings WHERE Status = 'Confirmed' AND Genre IN ('Action', 'Thriller') AND Tickets BETWEEN 2 AND 5 AND TicketPrice > 200 AND PaymentMode <> 'Cash';
2)SELECT MovieName, Tickets, TicketPrice, (Tickets * TicketPrice) AS Total_Amount FROM MovieBookings WHERE Status = 'Confirmed' ORDER BY Total_Amount DESC LIMIT 3;
3)SELECT SUM(Tickets) AS TotalTicketsSold, SUM(Tickets * TicketPrice) AS TotalRevenue, AVG(TicketPrice) AS AvgTicketPrice, MIN(TicketPrice) AS MinTicketPrice, MAX(TicketPrice) AS MaxTicketPrice FROM MovieBookings WHERE Status = 'Confirmed' AND PaymentMode IN ('UPI', 'Card');
4)SELECT * FROM MovieBookings WHERE (MovieName LIKE '%a%' OR MovieName LIKE '___') AND Rating IS NOT NULL AND Genre <> 'Romance' ORDER BY Rating DESC;
5)UPDATE MovieBookings SET TicketPrice = TicketPrice * 0.80 WHERE Status = 'Confirmed' AND Tickets >= 4 AND PaymentMode = 'UPI' AND Rating > 4.5;
6)INSERT INTO MovieBookings (BookingID, MovieName, Genre, Tickets, TicketPrice, PaymentMode, Status, Rating) VALUES (411, 'Amaran', 'Action', 3, 280, 'UPI', 'Pending', NULL); SELECT * FROM MovieBookings WHERE Status = 'Pending' AND (Tickets * TicketPrice) > 500;
