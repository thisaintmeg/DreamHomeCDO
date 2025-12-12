-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 08, 2025 at 06:51 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `dreamhome_pueblo`
--

-- --------------------------------------------------------

--
-- Table structure for table `appointment`
--

CREATE TABLE `appointment` (
  `appointment_id` int(11) NOT NULL,
  `property_id` int(11) NOT NULL,
  `customer_id` int(11) NOT NULL,
  `appointment_datetime` datetime NOT NULL,
  `duration_minutes` int(11) DEFAULT 60,
  `status` varchar(50) DEFAULT 'scheduled' COMMENT 'scheduled, confirmed, completed, cancelled, no_show',
  `notes` text DEFAULT NULL,
  `created_by` int(11) DEFAULT NULL COMMENT 'employee_id or customer_id',
  `date_created` datetime DEFAULT current_timestamp(),
  `date_updated` datetime DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `appointment`
--

INSERT INTO `appointment` (`appointment_id`, `property_id`, `customer_id`, `appointment_datetime`, `duration_minutes`, `status`, `notes`, `created_by`, `date_created`, `date_updated`) VALUES
(1, 7, 5, '2025-12-05 13:06:05', 30, 'cancelled', NULL, 5, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(2, 10, 2, '2025-12-11 13:06:05', 90, 'no_show', NULL, 2, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(3, 7, 5, '2026-01-04 13:06:05', 90, 'completed', NULL, 5, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(4, 6, 2, '2025-12-15 13:06:05', 60, 'no_show', NULL, 3, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(5, 15, 3, '2025-12-27 13:06:05', 90, 'no_show', NULL, 3, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(6, 4, 5, '2025-12-08 13:06:05', 90, 'cancelled', NULL, 3, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(7, 3, 2, '2025-12-31 13:06:05', 60, 'no_show', NULL, 4, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(8, 11, 4, '2025-12-06 13:06:05', 60, 'cancelled', NULL, 3, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(9, 11, 3, '2025-12-24 13:06:05', 120, 'scheduled', NULL, 3, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(10, 13, 3, '2025-12-13 13:06:05', 60, 'scheduled', NULL, 5, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(11, 3, 3, '2026-01-03 13:06:05', 90, 'cancelled', NULL, 3, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(12, 9, 2, '2025-12-23 13:06:05', 90, 'completed', NULL, 2, '2025-12-07 13:06:05', '2025-12-07 13:06:05');

-- --------------------------------------------------------

--
-- Table structure for table `customer`
--

CREATE TABLE `customer` (
  `customer_id` int(11) NOT NULL,
  `first_name` varchar(100) NOT NULL,
  `middle_name` varchar(100) DEFAULT NULL,
  `last_name` varchar(100) NOT NULL,
  `contact_number` varchar(20) DEFAULT NULL,
  `email_address` varchar(255) DEFAULT NULL,
  `barangay` varchar(100) DEFAULT NULL,
  `full_address` text DEFAULT NULL,
  `city` varchar(100) DEFAULT NULL,
  `password_hash` varchar(255) DEFAULT NULL,
  `date_registered` datetime DEFAULT current_timestamp(),
  `last_login` datetime DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT 1
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `customer`
--

INSERT INTO `customer` (`customer_id`, `first_name`, `middle_name`, `last_name`, `contact_number`, `email_address`, `barangay`, `full_address`, `city`, `password_hash`, `date_registered`, `last_login`, `is_active`) VALUES
(1, 'Jennifer', 'Ann', 'Lee', '+63-917-701-1111', 'jennifer.lee@email.com', 'Carmen', '111 Carmen Street', 'Cagayan de Oro', NULL, '2025-12-07 13:06:05', NULL, 1),
(2, 'Mark', 'Anthony', 'Tan', '+63-917-702-2222', 'mark.tan@email.com', 'Macasandig', '222 Macasandig Avenue', 'Cagayan de Oro', NULL, '2025-12-07 13:06:05', NULL, 1),
(3, 'Lisa', 'Marie', 'Chua', '+63-917-703-3333', 'lisa.chua@email.com', 'Lapasan', '333 Lapasan Road', 'Cagayan de Oro', NULL, '2025-12-07 13:06:05', NULL, 1),
(4, 'James', 'Patrick', 'Ong', '+63-917-704-4444', 'james.ong@email.com', 'Pueblo', '444 Pueblo Drive', 'Cagayan de Oro', NULL, '2025-12-07 13:06:05', NULL, 1),
(5, 'Michelle', 'Grace', 'Lim', '+63-917-705-5555', 'michelle.lim@email.com', 'Gusa', '555 Gusa Boulevard', 'Cagayan de Oro', NULL, '2025-12-07 13:06:05', NULL, 1);

-- --------------------------------------------------------

--
-- Table structure for table `message_communication`
--

CREATE TABLE `message_communication` (
  `message_id` int(11) NOT NULL,
  `customer_id` int(11) DEFAULT NULL,
  `owner_id` int(11) DEFAULT NULL,
  `employee_id` int(11) DEFAULT NULL COMMENT 'if message involves staff',
  `property_id` int(11) DEFAULT NULL,
  `message_content` text NOT NULL,
  `sender_type` varchar(50) NOT NULL COMMENT 'customer, owner, employee',
  `receiver_type` varchar(50) NOT NULL COMMENT 'customer, owner, employee',
  `is_read` tinyint(1) DEFAULT 0,
  `timestamp` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `message_communication`
--

INSERT INTO `message_communication` (`message_id`, `customer_id`, `owner_id`, `employee_id`, `property_id`, `message_content`, `sender_type`, `receiver_type`, `is_read`, `timestamp`) VALUES
(1, 0, 0, NULL, 1, 'Hello, I am interested in viewing this property. When is it available?', 'customer', '1', 1, '2025-12-07 13:06:05'),
(2, NULL, NULL, 1, 1, 'The property is available for viewing this weekend. Would Saturday 2PM work for you?', 'employee', '1', 0, '2025-12-07 13:06:05'),
(3, 0, 0, NULL, 1, 'Yes, Saturday 2PM works perfectly. Thank you!', 'customer', '1', 1, '2025-12-07 13:06:05'),
(4, 0, 0, NULL, 2, 'I have a question about the property price. Is it negotiable?', 'customer', '1', 0, '2025-12-07 13:06:05'),
(5, NULL, NULL, NULL, 1, 'Yes, the price is negotiable. We can discuss it during the viewing.', 'owner', '2', 0, '2025-12-07 13:06:05'),
(6, 0, 0, NULL, 3, 'What are the payment terms for this property?', 'customer', '1', 0, '2025-12-07 13:06:05'),
(7, NULL, NULL, 3, 1, 'We offer flexible payment plans. Let me send you the details.', 'employee', '3', 1, '2025-12-07 13:06:05');

-- --------------------------------------------------------

--
-- Table structure for table `property`
--

CREATE TABLE `property` (
  `property_id` int(11) NOT NULL,
  `owner_id` int(11) DEFAULT NULL,
  `title` varchar(255) NOT NULL,
  `description` text DEFAULT NULL,
  `price` decimal(15,2) NOT NULL,
  `listing_type` varchar(50) NOT NULL COMMENT 'sale, rent, lease',
  `property_type` varchar(50) DEFAULT NULL COMMENT 'house, condo, apartment, lot, commercial',
  `bedrooms` int(11) DEFAULT NULL,
  `bathrooms` int(11) DEFAULT NULL,
  `floor_area` decimal(10,2) DEFAULT NULL COMMENT 'in square meters',
  `lot_area` decimal(10,2) DEFAULT NULL COMMENT 'in square meters',
  `barangay` varchar(100) DEFAULT NULL,
  `full_address` text DEFAULT NULL,
  `city` varchar(100) DEFAULT 'Cagayan de Oro',
  `status` varchar(50) DEFAULT 'available' COMMENT 'available, sold, rented, pending, inactive',
  `featured` tinyint(1) DEFAULT 0,
  `date_posted` datetime DEFAULT current_timestamp(),
  `date_updated` datetime DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `property`
--

INSERT INTO `property` (`property_id`, `owner_id`, `title`, `description`, `price`, `listing_type`, `property_type`, `bedrooms`, `bathrooms`, `floor_area`, `lot_area`, `barangay`, `full_address`, `city`, `status`, `featured`, `date_posted`, `date_updated`) VALUES
(1, 5, 'House in Pueblo', 'Beautiful house located in Pueblo. 2 bedroom(s), 1 bathroom(s). Floor area: 115.1 sqm, Lot area: 392.73 sqm.', 10559.43, 'rent', 'house', 2, 1, 115.10, 392.73, 'Pueblo', '596 Pueblo Street, Pueblo, Cagayan de Oro', 'Cagayan de Oro', 'available', 0, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(2, 2, 'Condo in Bulua', 'Beautiful condo located in Bulua. 2 bedroom(s), 1 bathroom(s). Floor area: 33.98 sqm, Lot area: 96.79 sqm.', 29452.41, 'rent', 'condo', 2, 1, 33.98, 96.79, 'Bulua', '470 Bulua Street, Bulua, Cagayan de Oro', 'Cagayan de Oro', 'rented', 1, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(3, 5, 'Lot in Gusa', 'Beautiful lot located in Gusa. Floor area: None sqm, Lot area: 345.4 sqm.', 39873.89, 'rent', 'lot', NULL, NULL, NULL, 345.40, 'Gusa', '517 Gusa Street, Gusa, Cagayan de Oro', 'Cagayan de Oro', 'inactive', 0, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(4, 1, 'Commercial in Gusa', 'Beautiful commercial located in Gusa. Floor area: 34.6 sqm, Lot area: 250.6 sqm.', 32339.59, 'lease', 'commercial', NULL, NULL, 34.60, 250.60, 'Gusa', '480 Gusa Street, Gusa, Cagayan de Oro', 'Cagayan de Oro', 'rented', 1, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(5, 1, 'Condo in Gusa', 'Beautiful condo located in Gusa. 2 bedroom(s), 4 bathroom(s). Floor area: 70.67 sqm, Lot area: 254.76 sqm.', 63969.52, 'lease', 'condo', 2, 4, 70.67, 254.76, 'Gusa', '853 Gusa Street, Gusa, Cagayan de Oro', 'Cagayan de Oro', 'rented', 1, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(6, 5, 'Condo in Gusa', 'Beautiful condo located in Gusa. 2 bedroom(s), 3 bathroom(s). Floor area: 77.32 sqm, Lot area: 347.99 sqm.', 66618.02, 'lease', 'condo', 2, 3, 77.32, 347.99, 'Gusa', '541 Gusa Street, Gusa, Cagayan de Oro', 'Cagayan de Oro', 'sold', 0, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(7, 4, 'House in Kauswagan', 'Beautiful house located in Kauswagan. 2 bedroom(s), 2 bathroom(s). Floor area: 175.02 sqm, Lot area: 328.1 sqm.', 29143.49, 'lease', 'house', 2, 2, 175.02, 328.10, 'Kauswagan', '416 Kauswagan Street, Kauswagan, Cagayan de Oro', 'Cagayan de Oro', 'sold', 1, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(8, 5, 'Apartment in Lapasan', 'Beautiful apartment located in Lapasan. 3 bedroom(s), 2 bathroom(s). Floor area: 268.34 sqm, Lot area: 54.06 sqm.', 991270.77, 'sale', 'apartment', 3, 2, 268.34, 54.06, 'Lapasan', '283 Lapasan Street, Lapasan, Cagayan de Oro', 'Cagayan de Oro', 'inactive', 0, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(9, 5, 'House in Lapasan', 'Beautiful house located in Lapasan. 4 bedroom(s), 3 bathroom(s). Floor area: 269.71 sqm, Lot area: 93.08 sqm.', 27041.45, 'rent', 'house', 4, 3, 269.71, 93.08, 'Lapasan', '190 Lapasan Street, Lapasan, Cagayan de Oro', 'Cagayan de Oro', 'pending', 1, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(10, 2, 'Apartment in Gusa', 'Beautiful apartment located in Gusa. 5 bedroom(s), 1 bathroom(s). Floor area: 117.72 sqm, Lot area: 313.17 sqm.', 3693421.52, 'sale', 'apartment', 5, 1, 117.72, 313.17, 'Gusa', '293 Gusa Street, Gusa, Cagayan de Oro', 'Cagayan de Oro', 'sold', 0, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(11, 1, 'Condo in Gusa', 'Beautiful condo located in Gusa. 4 bedroom(s), 1 bathroom(s). Floor area: 142.19 sqm, Lot area: 259.81 sqm.', 3661697.85, 'sale', 'condo', 4, 1, 142.19, 259.81, 'Gusa', '915 Gusa Street, Gusa, Cagayan de Oro', 'Cagayan de Oro', 'available', 1, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(12, 2, 'Apartment in Nazareth', 'Beautiful apartment located in Nazareth. 5 bedroom(s), 3 bathroom(s). Floor area: 256.3 sqm, Lot area: 418.92 sqm.', 86432.32, 'lease', 'apartment', 5, 3, 256.30, 418.92, 'Nazareth', '518 Nazareth Street, Nazareth, Cagayan de Oro', 'Cagayan de Oro', 'rented', 0, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(13, 3, 'Lot in Macasandig', 'Beautiful lot located in Macasandig. Floor area: None sqm, Lot area: 475.62 sqm.', 2152980.09, 'sale', 'lot', NULL, NULL, NULL, 475.62, 'Macasandig', '255 Macasandig Street, Macasandig, Cagayan de Oro', 'Cagayan de Oro', 'inactive', 0, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(14, 5, 'House in Kauswagan', 'Beautiful house located in Kauswagan. 4 bedroom(s), 1 bathroom(s). Floor area: 205.27 sqm, Lot area: 212.71 sqm.', 80700.88, 'lease', 'house', 4, 1, 205.27, 212.71, 'Kauswagan', '696 Kauswagan Street, Kauswagan, Cagayan de Oro', 'Cagayan de Oro', 'pending', 1, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(15, 1, 'Apartment in Nazareth', 'Beautiful apartment located in Nazareth. 2 bedroom(s), 3 bathroom(s). Floor area: 221.66 sqm, Lot area: 144.83 sqm.', 2633472.03, 'sale', 'apartment', 2, 3, 221.66, 144.83, 'Nazareth', '625 Nazareth Street, Nazareth, Cagayan de Oro', 'Cagayan de Oro', 'rented', 1, '2025-12-07 13:06:05', '2025-12-07 13:06:05');

-- --------------------------------------------------------

--
-- Table structure for table `property_owner`
--

CREATE TABLE `property_owner` (
  `owner_id` int(11) NOT NULL,
  `first_name` varchar(100) NOT NULL,
  `middle_name` varchar(100) DEFAULT NULL,
  `last_name` varchar(100) NOT NULL,
  `contact_number` varchar(20) DEFAULT NULL,
  `email_address` varchar(255) DEFAULT NULL,
  `barangay` varchar(100) DEFAULT NULL,
  `full_address` text DEFAULT NULL,
  `city` varchar(100) DEFAULT NULL,
  `password_hash` varchar(255) DEFAULT NULL,
  `date_registered` datetime DEFAULT current_timestamp(),
  `last_login` datetime DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT 1
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `property_owner`
--

INSERT INTO `property_owner` (`owner_id`, `first_name`, `middle_name`, `last_name`, `contact_number`, `email_address`, `barangay`, `full_address`, `city`, `password_hash`, `date_registered`, `last_login`, `is_active`) VALUES
(1, 'Roberto', 'Santos', 'Cruz', '+63-917-601-1111', 'roberto.santos@email.com', 'Carmen', '123 Carmen Street, Carmen', 'Cagayan de Oro', NULL, '2025-12-07 13:06:05', NULL, 1),
(2, 'Maria', 'Gonzales', 'Reyes', '+63-917-602-2222', 'maria.gonzales@email.com', 'Macasandig', '456 Macasandig Avenue', 'Cagayan de Oro', NULL, '2025-12-07 13:06:05', NULL, 1),
(3, 'Jose', 'Fernandez', 'Lopez', '+63-917-603-3333', 'jose.fernandez@email.com', 'Lapasan', '789 Lapasan Road', 'Cagayan de Oro', NULL, '2025-12-07 13:06:05', NULL, 1),
(4, 'Carmen', 'Torres', 'Martinez', '+63-917-604-4444', 'carmen.torres@email.com', 'Pueblo', '321 Pueblo Drive', 'Cagayan de Oro', NULL, '2025-12-07 13:06:05', NULL, 1),
(5, 'Pedro', 'Ramos', 'Diaz', '+63-917-605-5555', 'pedro.ramos@email.com', 'Gusa', '654 Gusa Boulevard', 'Cagayan de Oro', NULL, '2025-12-07 13:06:05', NULL, 1);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `appointment`
--
ALTER TABLE `appointment`
  ADD PRIMARY KEY (`appointment_id`),
  ADD KEY `idx_property_id` (`property_id`),
  ADD KEY `idx_customer_id` (`customer_id`),
  ADD KEY `idx_appointment_datetime` (`appointment_datetime`),
  ADD KEY `idx_status` (`status`);

--
-- Indexes for table `customer`
--
ALTER TABLE `customer`
  ADD PRIMARY KEY (`customer_id`),
  ADD KEY `idx_email_address` (`email_address`),
  ADD KEY `idx_is_active` (`is_active`),
  ADD KEY `idx_date_registered` (`date_registered`);

--
-- Indexes for table `message_communication`
--
ALTER TABLE `message_communication`
  ADD PRIMARY KEY (`message_id`),
  ADD KEY `idx_customer_id` (`customer_id`),
  ADD KEY `idx_owner_id` (`owner_id`),
  ADD KEY `idx_employee_id` (`employee_id`),
  ADD KEY `idx_property_id` (`property_id`),
  ADD KEY `idx_sender_type` (`sender_type`),
  ADD KEY `idx_timestamp` (`timestamp`),
  ADD KEY `idx_is_read` (`is_read`);

--
-- Indexes for table `property`
--
ALTER TABLE `property`
  ADD PRIMARY KEY (`property_id`),
  ADD KEY `idx_owner_id` (`owner_id`),
  ADD KEY `idx_listing_type` (`listing_type`),
  ADD KEY `idx_property_type` (`property_type`),
  ADD KEY `idx_status` (`status`),
  ADD KEY `idx_barangay` (`barangay`),
  ADD KEY `idx_price` (`price`),
  ADD KEY `idx_featured` (`featured`),
  ADD KEY `idx_date_posted` (`date_posted`);

--
-- Indexes for table `property_owner`
--
ALTER TABLE `property_owner`
  ADD PRIMARY KEY (`owner_id`),
  ADD KEY `idx_email_address` (`email_address`),
  ADD KEY `idx_is_active` (`is_active`),
  ADD KEY `idx_date_registered` (`date_registered`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `appointment`
--
ALTER TABLE `appointment`
  MODIFY `appointment_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=13;

--
-- AUTO_INCREMENT for table `customer`
--
ALTER TABLE `customer`
  MODIFY `customer_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `message_communication`
--
ALTER TABLE `message_communication`
  MODIFY `message_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `property`
--
ALTER TABLE `property`
  MODIFY `property_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=16;

--
-- AUTO_INCREMENT for table `property_owner`
--
ALTER TABLE `property_owner`
  MODIFY `owner_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
