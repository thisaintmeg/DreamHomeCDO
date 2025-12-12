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
-- Database: `dreamhome_main`
--

-- --------------------------------------------------------

--
-- Table structure for table `admin`
--

CREATE TABLE `admin` (
  `admin_id` int(11) NOT NULL,
  `first_name` varchar(100) DEFAULT NULL,
  `last_name` varchar(100) DEFAULT NULL,
  `email_address` varchar(255) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `role` varchar(50) NOT NULL,
  `branch_key` varchar(50) DEFAULT NULL,
  `account_created` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `admin`
--

INSERT INTO `admin` (`admin_id`, `first_name`, `last_name`, `email_address`, `password_hash`, `role`, `branch_key`, `account_created`) VALUES
(1, 'Super', 'Admin', 'admin@gmail.com', 'scrypt:32768:8:1$KdtBUGnRosNw06xx$f950b8007189d2019ebdd35c867f853b2cec40098c414a16882c44f64a258cbb26290dc807b2f90e9b617f4b3113c37edc3ffce24c9fb33e032d0e73b88080b8', 'admin', 'main', '2025-12-03 10:17:06');

-- --------------------------------------------------------

--
-- Table structure for table `branch`
--

CREATE TABLE `branch` (
  `branch_id` int(11) NOT NULL,
  `branch_key` varchar(50) NOT NULL,
  `branch_name` varchar(255) NOT NULL,
  `street` varchar(255) DEFAULT NULL,
  `barangay` varchar(100) DEFAULT NULL,
  `city` varchar(100) DEFAULT NULL,
  `contact_number` varchar(20) DEFAULT NULL,
  `email` varchar(255) DEFAULT NULL,
  `date_created` datetime DEFAULT current_timestamp(),
  `is_active` tinyint(1) DEFAULT 1
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `branch`
--

INSERT INTO `branch` (`branch_id`, `branch_key`, `branch_name`, `street`, `barangay`, `city`, `contact_number`, `email`, `date_created`, `is_active`) VALUES
(1, 'main', 'Main Office', 'Velez Street', 'Downtown', 'Cagayan de Oro', '+63-XXX-XXX-XXXX', NULL, '2025-12-06 13:08:40', 1),
(2, 'pueblo', 'Pueblo Branch', 'Pueblo Drive', 'Pueblo', 'Cagayan de Oro', '+63-XXX-XXX-XXXX', NULL, '2025-12-06 13:08:40', 1),
(3, 'lapasan', 'Lapasan Branch', 'Lapasan Highway', 'Lapasan', 'Cagayan de Oro', '+63-XXX-XXX-XXXX', NULL, '2025-12-06 13:08:40', 1);

-- --------------------------------------------------------

--
-- Table structure for table `employee`
--

CREATE TABLE `employee` (
  `employee_id` int(11) NOT NULL,
  `first_name` varchar(100) NOT NULL,
  `last_name` varchar(100) NOT NULL,
  `middle_name` varchar(100) DEFAULT NULL,
  `email_address` varchar(255) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `role` varchar(50) NOT NULL COMMENT 'admin, manager, staff',
  `branch_key` varchar(50) DEFAULT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `account_created` datetime DEFAULT current_timestamp(),
  `last_login` datetime DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT 1
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `employee`
--

INSERT INTO `employee` (`employee_id`, `first_name`, `last_name`, `middle_name`, `email_address`, `password_hash`, `role`, `branch_key`, `phone`, `account_created`, `last_login`, `is_active`) VALUES
(1, 'Super', 'Admin', NULL, 'admin@gmail.com', 'scrypt:32768:8:1$KdtBUGnRosNw06xx$f950b8007189d2019ebdd35c867f853b2cec40098c414a16882c44f64a258cbb26290dc807b2f90e9b617f4b3113c37edc3ffce24c9fb33e032d0e73b88080b8', 'admin', 'main', NULL, '2025-12-06 13:08:40', NULL, 1),
(7, 'Super', 'Admin', NULL, 'admin@dreamhomecdo.com', 'scrypt:32768:8:1$TkHlOirOY0teqVjb$2d5c666ac607c533d6fde1f625fdca7f016f26f6bd2d423e981a547d7b2e5b10447b3b930644102a902dfd8af7b98a1d34ca592625c3ec88b57dc2f3397e9e03', 'admin', 'main', '+63-917-123-4567', '2025-12-07 13:06:04', NULL, 1),
(8, 'Maria', 'Santos', 'Cruz', 'maria.santos@dreamhomecdo.com', 'scrypt:32768:8:1$NoFdK85l4h43gogR$51f7557d68e1dd4019edb918b57426037d4641b030ecd3fc99bb733b015184ed5ce6c9297e6e12a8e6db0fcca6d2c32aa9d461abfe8211f02ae0d94e6fadf6c3', 'manager', 'pueblo', '+63-917-234-5678', '2025-12-07 13:06:04', NULL, 1),
(9, 'Juan', 'Dela Cruz', 'Reyes', 'juan.delacruz@dreamhomecdo.com', 'scrypt:32768:8:1$GQoFhmja2YJL7PhJ$7fcc1ce525ea327f8b008b7ff0c1373d98c3ae58ec1dc18bb2cb0250752bb624965ae7dcc937f1e2c05f98bb479a84fe9d7f0690c8de529f0806f40d31e3bec4', 'staff', 'pueblo', '+63-917-345-6789', '2025-12-07 13:06:04', NULL, 1),
(10, 'Ana', 'Garcia', 'Lopez', 'ana.garcia@dreamhomecdo.com', 'scrypt:32768:8:1$wTJDV6AmdT1yEyqO$39f1b925183e96f59ae0a4dc04b2784f4d7823cf0a996f9de4cabb4151cb6b0a14988ca50ea411bcfcda31b08430f954390cb1dfbfeb32382e60f8e9a30dff13', 'manager', 'lapasan', '+63-917-456-7890', '2025-12-07 13:06:04', NULL, 1),
(11, 'Carlos', 'Rodriguez', 'Martinez', 'carlos.rodriguez@dreamhomecdo.com', 'scrypt:32768:8:1$apKkMD4qJ6672pyQ$d7d79a2c7568a146f65e84db32603d37a1eff5fdb04b5e24b390ee9cc0a620c941561ca160f08942ced4fb38d38e9c3754e9ae5e19d311adce12bb1c81baa1fb', 'staff', 'lapasan', '+63-917-567-8901', '2025-12-07 13:06:04', NULL, 1);

-- --------------------------------------------------------

--
-- Table structure for table `events`
--

CREATE TABLE `events` (
  `event_id` int(11) NOT NULL,
  `branch_key` varchar(50) NOT NULL,
  `event_name` varchar(255) NOT NULL,
  `event_type` varchar(50) DEFAULT NULL COMMENT 'property_viewing, open_house, meeting, training',
  `description` text DEFAULT NULL,
  `event_date` datetime NOT NULL,
  `end_date` datetime DEFAULT NULL,
  `location` varchar(255) DEFAULT NULL,
  `organizer_id` int(11) DEFAULT NULL COMMENT 'employee_id',
  `property_id` int(11) DEFAULT NULL,
  `max_attendees` int(11) DEFAULT NULL,
  `status` varchar(50) DEFAULT 'scheduled' COMMENT 'scheduled, ongoing, completed, cancelled',
  `date_created` datetime DEFAULT current_timestamp(),
  `date_updated` datetime DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `events`
--

INSERT INTO `events` (`event_id`, `branch_key`, `event_name`, `event_type`, `description`, `event_date`, `end_date`, `location`, `organizer_id`, `property_id`, `max_attendees`, `status`, `date_created`, `date_updated`) VALUES
(1, 'pueblo', 'Meeting Event', 'meeting', 'Sample meeting event description', '2025-12-27 13:06:05', '2025-12-27 14:06:05', 'Pueblo Branch Office', 5, NULL, 48, 'cancelled', '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(2, 'lapasan', 'Open House Event', 'open_house', 'Sample open_house event description', '2025-12-31 13:06:05', '2025-12-31 14:06:05', 'Lapasan Branch Office', 5, NULL, 25, 'scheduled', '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(3, 'pueblo', 'Meeting Event', 'meeting', 'Sample meeting event description', '2025-12-21 13:06:05', '2025-12-21 14:06:05', 'Pueblo Branch Office', 4, NULL, 48, 'completed', '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(4, 'lapasan', 'Meeting Event', 'meeting', 'Sample meeting event description', '2026-01-04 13:06:05', '2026-01-04 15:06:05', 'Lapasan Branch Office', 2, NULL, 42, 'ongoing', '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(5, 'pueblo', 'Training Event', 'training', 'Sample training event description', '2025-12-21 13:06:05', '2025-12-21 15:06:05', 'Pueblo Branch Office', 4, NULL, 46, 'completed', '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(6, 'lapasan', 'Training Event', 'training', 'Sample training event description', '2025-12-18 13:06:05', '2025-12-18 15:06:05', 'Lapasan Branch Office', 2, NULL, 31, 'completed', '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(7, 'lapasan', 'Meeting Event', 'meeting', 'Sample meeting event description', '2025-12-23 13:06:05', '2025-12-23 16:06:05', 'Lapasan Branch Office', 2, NULL, 39, 'completed', '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(8, 'lapasan', 'Training Event', 'training', 'Sample training event description', '2026-01-03 13:06:05', '2026-01-03 14:06:05', 'Lapasan Branch Office', 2, NULL, 46, 'scheduled', '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(9, 'lapasan', 'Meeting Event', 'meeting', 'Sample meeting event description', '2026-01-01 13:06:05', '2026-01-01 14:06:05', 'Lapasan Branch Office', 4, NULL, 28, 'scheduled', '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(10, 'lapasan', 'Open House Event', 'open_house', 'Sample open_house event description', '2025-12-19 13:06:05', '2025-12-19 14:06:05', 'Lapasan Branch Office', 5, NULL, 10, 'completed', '2025-12-07 13:06:05', '2025-12-07 13:06:05');

-- --------------------------------------------------------

--
-- Table structure for table `transactions`
--

CREATE TABLE `transactions` (
  `transaction_id` int(11) NOT NULL,
  `branch_key` varchar(50) NOT NULL,
  `transaction_type` varchar(50) NOT NULL COMMENT 'rental, sale, deposit, payment',
  `property_id` int(11) DEFAULT NULL,
  `customer_id` int(11) DEFAULT NULL,
  `owner_id` int(11) DEFAULT NULL,
  `amount` decimal(15,2) NOT NULL,
  `currency` varchar(3) DEFAULT 'PHP',
  `transaction_date` datetime NOT NULL,
  `status` varchar(50) DEFAULT 'pending' COMMENT 'pending, completed, cancelled, refunded',
  `payment_method` varchar(50) DEFAULT NULL,
  `reference_number` varchar(100) DEFAULT NULL,
  `notes` text DEFAULT NULL,
  `created_by` int(11) DEFAULT NULL COMMENT 'employee_id',
  `date_created` datetime DEFAULT current_timestamp(),
  `date_updated` datetime DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `transactions`
--

INSERT INTO `transactions` (`transaction_id`, `branch_key`, `transaction_type`, `property_id`, `customer_id`, `owner_id`, `amount`, `currency`, `transaction_date`, `status`, `payment_method`, `reference_number`, `notes`, `created_by`, `date_created`, `date_updated`) VALUES
(1, 'pueblo', 'sale', NULL, NULL, NULL, 415806.60, 'PHP', '2025-11-08 13:06:05', 'pending', NULL, NULL, NULL, 5, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(2, 'lapasan', 'payment', 9, NULL, NULL, 156956.20, 'PHP', '2025-12-04 13:06:05', 'cancelled', NULL, NULL, NULL, 5, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(3, 'lapasan', 'rental', 5, NULL, 1, 213188.17, 'PHP', '2025-11-05 13:06:05', 'completed', 'check', 'REF-34380', NULL, 2, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(4, 'pueblo', 'sale', 6, 3, NULL, 407726.07, 'PHP', '2025-11-13 13:06:05', 'completed', 'check', 'REF-52218', NULL, 2, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(5, 'pueblo', 'deposit', NULL, NULL, 1, 196337.33, 'PHP', '2025-09-15 13:06:05', 'completed', 'check', 'REF-79274', NULL, 2, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(6, 'lapasan', 'sale', NULL, 5, NULL, 62552.42, 'PHP', '2025-10-29 13:06:05', 'completed', 'cash', 'REF-51182', NULL, 5, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(7, 'pueblo', 'rental', 6, 1, NULL, 409143.34, 'PHP', '2025-11-06 13:06:05', 'cancelled', NULL, NULL, NULL, 4, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(8, 'pueblo', 'rental', NULL, NULL, 1, 355575.27, 'PHP', '2025-10-28 13:06:05', 'completed', 'check', 'REF-87451', NULL, 3, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(9, 'lapasan', 'sale', NULL, NULL, NULL, 134871.81, 'PHP', '2025-11-30 13:06:05', 'completed', 'cash', 'REF-59608', NULL, 2, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(10, 'pueblo', 'deposit', NULL, NULL, 5, 345847.34, 'PHP', '2025-09-30 13:06:05', 'pending', NULL, NULL, NULL, 5, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(11, 'pueblo', 'sale', NULL, 5, NULL, 149137.97, 'PHP', '2025-09-17 13:06:05', 'pending', NULL, NULL, NULL, 3, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(12, 'pueblo', 'sale', 7, 4, 2, 309390.20, 'PHP', '2025-11-19 13:06:05', 'completed', 'cash', 'REF-35775', NULL, 3, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(13, 'pueblo', 'rental', NULL, 2, NULL, 139412.50, 'PHP', '2025-10-12 13:06:05', 'pending', NULL, NULL, NULL, 5, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(14, 'lapasan', 'payment', 10, NULL, NULL, 307725.06, 'PHP', '2025-10-13 13:06:05', 'completed', 'bank_transfer', 'REF-65433', NULL, 2, '2025-12-07 13:06:05', '2025-12-07 13:06:05'),
(15, 'pueblo', 'rental', NULL, NULL, NULL, 98073.51, 'PHP', '2025-10-13 13:06:05', 'completed', 'cash', 'REF-12569', NULL, 4, '2025-12-07 13:06:05', '2025-12-07 13:06:05');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `user_id` int(11) NOT NULL,
  `fullname` varchar(100) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `password` varchar(255) DEFAULT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `is_active` tinyint(1) DEFAULT 1
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`user_id`, `fullname`, `email`, `password`, `phone`, `created_at`, `is_active`) VALUES
(1, 'John Michael Smith', 'john.smith@email.com', 'scrypt:32768:8:1$PBochT8z35JBfMzp$0f39da065d0ca845ac2af49a1940193b646ac9011cb71ac848f0e752af81321892e3f6e39c77fc5a69184ff1dc44d498e323c4b11731f929cad621e4b0a3804f', '+63-917-111-1111', '2025-12-07 05:06:04', 1),
(2, 'Sarah Jane Johnson', 'sarah.johnson@email.com', 'scrypt:32768:8:1$gIQdU3pbTtRNfQY2$4799e37551edf82c02a13d77ac0a269d3b95dcc50863198f7870cd846d37b03a3f65e5cd1c360ffbada9397b7a5b5365048dfbb1d82876ff74a11dec4cb41313', '+63-917-222-2222', '2025-12-07 05:06:05', 1),
(3, 'Robert James Williams', 'robert.williams@email.com', 'scrypt:32768:8:1$YMwFg3qqmHNhO53k$92319f9c16c3b484c2fa0391a63fbaf6004b65b3995246532b7403c8fe49a47b83981b1a1eca4f7d8d2c2b5a9b56e1079a5919a66b139827b6dfb72ebaa7bd54', '+63-917-333-3333', '2025-12-07 05:06:05', 1),
(4, 'Emily Rose Brown', 'emily.brown@email.com', 'scrypt:32768:8:1$N8LMGUdVNFn0l1Js$fb7e5bf9c7958169bba578a0182865fd41f75b331aacb094eeddcbb6acbea2597bd1375b1fb6e401aa427288c7926380ecb43219173a0c390b19ed90fa1f6b5e', '+63-917-444-4444', '2025-12-07 05:06:05', 1),
(5, 'Michael David Jones', 'michael.jones@email.com', 'scrypt:32768:8:1$W1JP7rnEPOQgcQzF$6d3df688f07fcd6f2e185adc5c23a0938957de882983656a1b3b4379035f3318564451cd2f1a056d9a50dfaf8c8bc68b5e9e0dab324981c4c373b9c6e68c1406', '+63-917-555-5555', '2025-12-07 05:06:05', 1);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `admin`
--
ALTER TABLE `admin`
  ADD PRIMARY KEY (`admin_id`),
  ADD UNIQUE KEY `email_address` (`email_address`);

--
-- Indexes for table `branch`
--
ALTER TABLE `branch`
  ADD PRIMARY KEY (`branch_id`),
  ADD UNIQUE KEY `branch_key` (`branch_key`),
  ADD KEY `idx_is_active` (`is_active`);

--
-- Indexes for table `employee`
--
ALTER TABLE `employee`
  ADD PRIMARY KEY (`employee_id`),
  ADD UNIQUE KEY `email_address` (`email_address`),
  ADD KEY `idx_role` (`role`),
  ADD KEY `idx_branch_key` (`branch_key`),
  ADD KEY `idx_is_active` (`is_active`);

--
-- Indexes for table `events`
--
ALTER TABLE `events`
  ADD PRIMARY KEY (`event_id`),
  ADD KEY `idx_branch_key` (`branch_key`),
  ADD KEY `idx_event_type` (`event_type`),
  ADD KEY `idx_event_date` (`event_date`),
  ADD KEY `idx_status` (`status`),
  ADD KEY `idx_property_id` (`property_id`);

--
-- Indexes for table `transactions`
--
ALTER TABLE `transactions`
  ADD PRIMARY KEY (`transaction_id`),
  ADD KEY `idx_branch_key` (`branch_key`),
  ADD KEY `idx_transaction_type` (`transaction_type`),
  ADD KEY `idx_property_id` (`property_id`),
  ADD KEY `idx_customer_id` (`customer_id`),
  ADD KEY `idx_owner_id` (`owner_id`),
  ADD KEY `idx_status` (`status`),
  ADD KEY `idx_transaction_date` (`transaction_date`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`user_id`),
  ADD UNIQUE KEY `email` (`email`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `admin`
--
ALTER TABLE `admin`
  MODIFY `admin_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `branch`
--
ALTER TABLE `branch`
  MODIFY `branch_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=16;

--
-- AUTO_INCREMENT for table `employee`
--
ALTER TABLE `employee`
  MODIFY `employee_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=12;

--
-- AUTO_INCREMENT for table `events`
--
ALTER TABLE `events`
  MODIFY `event_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT for table `transactions`
--
ALTER TABLE `transactions`
  MODIFY `transaction_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=16;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `user_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
