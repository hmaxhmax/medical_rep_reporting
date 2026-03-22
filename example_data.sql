INSERT INTO grades (name) VALUES ('A'), ('B'), ('C');
INSERT INTO regions (name) VALUES ('East'), ('West'), ('Central');
INSERT INTO contacts (name, specialty, address, phone, email, grade_id, am_work, region_id, latitude, longitude)
  VALUES ('Dr. Alice', 'Cardiology', '123 Main St', '555-1234', 'alice@example.com', 1, 'Morning', 1, 40.7128, -74.0060),
         ('Dr. Bob', 'Pediatrics', '456 Oak Ave', '555-5678', 'bob@example.com', 2, 'Full Day', 2, 34.0522, -118.2437);
