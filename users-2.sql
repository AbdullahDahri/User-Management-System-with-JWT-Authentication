-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: localhost
-- Generation Time: Jun 29, 2026 at 09:59 PM
-- Server version: 10.4.28-MariaDB
-- PHP Version: 8.2.4

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `UserManagementSystem`
--

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `Id` int(11) NOT NULL,
  `name` varchar(20) NOT NULL,
  `email` text NOT NULL,
  `age` int(11) DEFAULT NULL,
  `password` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`Id`, `name`, `email`, `age`, `password`) VALUES
(2, 'Maham Dahri', 'MahamDahri@gmail.com', 21, ''),
(3, 'Muskan Dahri', 'MuskanDahri@gmail.com', 18, ''),
(4, 'Abdullah', 'abdullah@gmail.com', 20, '$2b$12$DhDFpqWT9YFfm7VycoG3V.ZzBJqX6ZH2hT/ehY0kje9RANNJq2Ezm'),
(5, 'Ali', 'ali123@gmail.com', 22, '$2b$12$pzyE.Z2h8NvWNDFEbRldn.9sG/YSqpcORyDpmFb6VhnojlBDcsliq'),
(6, 'Vivek Kumar', 'vivek1@gmail.com', 23, '$2b$12$TkeZz2KvAA56murMRYM8ce/oqXb.rLkqz8UWO6rCxtT0mZxv.zl6S'),
(8, 'Ahmed Ali', 'ahmedali@gmail.com', 21, '$2b$12$KHYf/r9TX6sVIsjJR5pAh.D1Z/0O/kIuy1J50TRLSILzYtzO1G3Ua');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`Id`),
  ADD UNIQUE KEY `email` (`email`) USING HASH;

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `Id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
