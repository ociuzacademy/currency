-- phpMyAdmin SQL Dump
-- version 5.2.0
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1:3306
-- Generation Time: Aug 18, 2026 at 09:00 AM
-- Server version: 8.0.31
-- PHP Version: 8.0.26

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `db_fake`
--

-- --------------------------------------------------------

--
-- Table structure for table `auth_group`
--

DROP TABLE IF EXISTS `auth_group`;
CREATE TABLE IF NOT EXISTS `auth_group` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_group_permissions`
--

DROP TABLE IF EXISTS `auth_group_permissions`;
CREATE TABLE IF NOT EXISTS `auth_group_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_permission`
--

DROP TABLE IF EXISTS `auth_permission`;
CREATE TABLE IF NOT EXISTS `auth_permission` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`)
) ENGINE=InnoDB AUTO_INCREMENT=45 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add log entry', 1, 'add_logentry'),
(2, 'Can change log entry', 1, 'change_logentry'),
(3, 'Can delete log entry', 1, 'delete_logentry'),
(4, 'Can view log entry', 1, 'view_logentry'),
(5, 'Can add permission', 3, 'add_permission'),
(6, 'Can change permission', 3, 'change_permission'),
(7, 'Can delete permission', 3, 'delete_permission'),
(8, 'Can view permission', 3, 'view_permission'),
(9, 'Can add group', 2, 'add_group'),
(10, 'Can change group', 2, 'change_group'),
(11, 'Can delete group', 2, 'delete_group'),
(12, 'Can view group', 2, 'view_group'),
(13, 'Can add user', 4, 'add_user'),
(14, 'Can change user', 4, 'change_user'),
(15, 'Can delete user', 4, 'delete_user'),
(16, 'Can view user', 4, 'view_user'),
(17, 'Can add content type', 5, 'add_contenttype'),
(18, 'Can change content type', 5, 'change_contenttype'),
(19, 'Can delete content type', 5, 'delete_contenttype'),
(20, 'Can view content type', 5, 'view_contenttype'),
(21, 'Can add session', 6, 'add_session'),
(22, 'Can change session', 6, 'change_session'),
(23, 'Can delete session', 6, 'delete_session'),
(24, 'Can view session', 6, 'view_session'),
(25, 'Can add tbl_ feedback', 8, 'add_tbl_feedback'),
(26, 'Can change tbl_ feedback', 8, 'change_tbl_feedback'),
(27, 'Can delete tbl_ feedback', 8, 'delete_tbl_feedback'),
(28, 'Can view tbl_ feedback', 8, 'view_tbl_feedback'),
(29, 'Can add tbl_ note', 9, 'add_tbl_note'),
(30, 'Can change tbl_ note', 9, 'change_tbl_note'),
(31, 'Can delete tbl_ note', 9, 'delete_tbl_note'),
(32, 'Can view tbl_ note', 9, 'view_tbl_note'),
(33, 'Can add tbl_police', 10, 'add_tbl_police'),
(34, 'Can change tbl_police', 10, 'change_tbl_police'),
(35, 'Can delete tbl_police', 10, 'delete_tbl_police'),
(36, 'Can view tbl_police', 10, 'view_tbl_police'),
(37, 'Can add tbl_ user', 11, 'add_tbl_user'),
(38, 'Can change tbl_ user', 11, 'change_tbl_user'),
(39, 'Can delete tbl_ user', 11, 'delete_tbl_user'),
(40, 'Can view tbl_ user', 11, 'view_tbl_user'),
(41, 'Can add tbl_ currency', 7, 'add_tbl_currency'),
(42, 'Can change tbl_ currency', 7, 'change_tbl_currency'),
(43, 'Can delete tbl_ currency', 7, 'delete_tbl_currency'),
(44, 'Can view tbl_ currency', 7, 'view_tbl_currency');

-- --------------------------------------------------------

--
-- Table structure for table `auth_user`
--

DROP TABLE IF EXISTS `auth_user`;
CREATE TABLE IF NOT EXISTS `auth_user` (
  `id` int NOT NULL AUTO_INCREMENT,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_groups`
--

DROP TABLE IF EXISTS `auth_user_groups`;
CREATE TABLE IF NOT EXISTS `auth_user_groups` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `group_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_user_permissions`
--

DROP TABLE IF EXISTS `auth_user_user_permissions`;
CREATE TABLE IF NOT EXISTS `auth_user_user_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `currencyapp_tbl_currency`
--

DROP TABLE IF EXISTS `currencyapp_tbl_currency`;
CREATE TABLE IF NOT EXISTS `currencyapp_tbl_currency` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(300) NOT NULL,
  `image` varchar(100) NOT NULL,
  `user_id_id` bigint DEFAULT NULL,
  `result` varchar(50) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `currencyApp_tbl_curr_user_id_id_8398c6c3_fk_currencyA` (`user_id_id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `currencyapp_tbl_currency`
--

INSERT INTO `currencyapp_tbl_currency` (`id`, `name`, `image`, `user_id_id`, `result`) VALUES
(1, 'f3.jpg', 'currency/f3_3bUeZpM.jpg', 5, 'Counterfeit'),
(2, '500_s1.jpg', 'currency/500_s1_ux19vEp.jpg', 5, 'Genuine'),
(3, '2000_f6.jpg', 'currency/2000_f6_BdOsL5a.jpg', 5, 'Genuine'),
(4, 'f4.jpg', 'currency/f4.jpg', 5, 'Counterfeit'),
(5, '2000_s2.jpg', 'currency/2000_s2.jpg', 5, 'Genuine');

-- --------------------------------------------------------

--
-- Table structure for table `currencyapp_tbl_feedback`
--

DROP TABLE IF EXISTS `currencyapp_tbl_feedback`;
CREATE TABLE IF NOT EXISTS `currencyapp_tbl_feedback` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(300) NOT NULL,
  `email` varchar(300) NOT NULL,
  `subject` varchar(300) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `currencyapp_tbl_feedback`
--

INSERT INTO `currencyapp_tbl_feedback` (`id`, `name`, `email`, `subject`) VALUES
(1, 'Anitta Baiju', 'anittabaiju369@gmail.com', 'Good Site');

-- --------------------------------------------------------

--
-- Table structure for table `currencyapp_tbl_note`
--

DROP TABLE IF EXISTS `currencyapp_tbl_note`;
CREATE TABLE IF NOT EXISTS `currencyapp_tbl_note` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(300) NOT NULL,
  `slnumber` varchar(50) NOT NULL,
  `note_type` varchar(300) NOT NULL,
  `amount` varchar(300) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `currencyapp_tbl_police`
--

DROP TABLE IF EXISTS `currencyapp_tbl_police`;
CREATE TABLE IF NOT EXISTS `currencyapp_tbl_police` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `password` varchar(50) NOT NULL,
  `email` varchar(300) NOT NULL,
  `phone` varchar(300) NOT NULL,
  `user_type` varchar(20) NOT NULL,
  `place` varchar(20) NOT NULL,
  `img` varchar(100) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `currencyapp_tbl_police`
--

INSERT INTO `currencyapp_tbl_police` (`id`, `name`, `password`, `email`, `phone`, `user_type`, `place`, `img`) VALUES
(1, 'Ajay', 'ajay123', 'ajay@gmail.com', '7012589745', 'police', 'Thrissur', 'policeimg/demo1_4mf2zkR.png');

-- --------------------------------------------------------

--
-- Table structure for table `currencyapp_tbl_user`
--

DROP TABLE IF EXISTS `currencyapp_tbl_user`;
CREATE TABLE IF NOT EXISTS `currencyapp_tbl_user` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `password` varchar(50) NOT NULL,
  `email` varchar(300) NOT NULL,
  `phone` varchar(300) NOT NULL,
  `user_type` varchar(20) NOT NULL,
  `place` varchar(20) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `currencyapp_tbl_user`
--

INSERT INTO `currencyapp_tbl_user` (`id`, `name`, `password`, `email`, `phone`, `user_type`, `place`) VALUES
(1, 'Anitta Baiju', 'anitta', 'anittabaiju369@gmail.com', '7012589455', 'User', 'Thrissur'),
(2, 'Admin', 'admin', 'admin@gmail.com', '7012568255', 'Admin', ''),
(4, 'Eva M', 'eva123', 'eva@dummy.com', '7012568255', 'User', 'ABACD'),
(5, 'Aneetta Baiju', 'anitta123', 'anittabaiju58@gmail.com', '9876543210', 'User', 'anitta123');

-- --------------------------------------------------------

--
-- Table structure for table `django_admin_log`
--

DROP TABLE IF EXISTS `django_admin_log`;
CREATE TABLE IF NOT EXISTS `django_admin_log` (
  `id` int NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint UNSIGNED NOT NULL,
  `change_message` longtext NOT NULL,
  `content_type_id` int DEFAULT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`)
) ;

-- --------------------------------------------------------

--
-- Table structure for table `django_content_type`
--

DROP TABLE IF EXISTS `django_content_type`;
CREATE TABLE IF NOT EXISTS `django_content_type` (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=InnoDB AUTO_INCREMENT=12 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(2, 'auth', 'group'),
(3, 'auth', 'permission'),
(4, 'auth', 'user'),
(5, 'contenttypes', 'contenttype'),
(7, 'currencyApp', 'tbl_currency'),
(8, 'currencyApp', 'tbl_feedback'),
(9, 'currencyApp', 'tbl_note'),
(10, 'currencyApp', 'tbl_police'),
(11, 'currencyApp', 'tbl_user'),
(6, 'sessions', 'session');

-- --------------------------------------------------------

--
-- Table structure for table `django_migrations`
--

DROP TABLE IF EXISTS `django_migrations`;
CREATE TABLE IF NOT EXISTS `django_migrations` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2026-06-04 08:12:17.511187'),
(2, 'auth', '0001_initial', '2026-06-04 08:12:18.103967'),
(3, 'admin', '0001_initial', '2026-06-04 08:12:18.216421'),
(4, 'admin', '0002_logentry_remove_auto_add', '2026-06-04 08:12:18.222600'),
(5, 'admin', '0003_logentry_add_action_flag_choices', '2026-06-04 08:12:18.229397'),
(6, 'contenttypes', '0002_remove_content_type_name', '2026-06-04 08:12:18.299779'),
(7, 'auth', '0002_alter_permission_name_max_length', '2026-06-04 08:12:18.356014'),
(8, 'auth', '0003_alter_user_email_max_length', '2026-06-04 08:12:18.381937'),
(9, 'auth', '0004_alter_user_username_opts', '2026-06-04 08:12:18.388188'),
(10, 'auth', '0005_alter_user_last_login_null', '2026-06-04 08:12:18.464775'),
(11, 'auth', '0006_require_contenttypes_0002', '2026-06-04 08:12:18.466262'),
(12, 'auth', '0007_alter_validators_add_error_messages', '2026-06-04 08:12:18.471900'),
(13, 'auth', '0008_alter_user_username_max_length', '2026-06-04 08:12:18.527285'),
(14, 'auth', '0009_alter_user_last_name_max_length', '2026-06-04 08:12:18.590002'),
(15, 'auth', '0010_alter_group_name_max_length', '2026-06-04 08:12:18.602605'),
(16, 'auth', '0011_update_proxy_permissions', '2026-06-04 08:12:18.609801'),
(17, 'auth', '0012_alter_user_first_name_max_length', '2026-06-04 08:12:18.668198'),
(18, 'currencyApp', '0001_initial', '2026-06-04 08:12:18.820643'),
(19, 'sessions', '0001_initial', '2026-06-04 08:12:18.846711'),
(20, 'currencyApp', '0002_remove_tbl_currency_note_id_tbl_currency_result', '2026-06-04 08:47:59.506747');

-- --------------------------------------------------------

--
-- Table structure for table `django_session`
--

DROP TABLE IF EXISTS `django_session`;
CREATE TABLE IF NOT EXISTS `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('7vsvut24tvj6wqxen4kyg1fkgjnqu6bs', 'eyJpZCI6MX0:1wl1b2:1ATB_MMnePuI5GXifmjmWXe5u57fRMPeJ90RAorFnKU', '2026-08-01 09:44:36.180271'),
('irl6uvt9ftc1lanbgiuoooky3de2ro00', 'e30:1wV604:K8Tz4-PCFzkkni6hYYdAkaONU8pPRt2Q0dZnIxh35fY', '2026-06-18 11:12:36.967970'),
('rqb1y7lcjvwp5xh7mo8mybjwg5h1f9fa', 'e30:1wwFfb:FNapbn7ly2Tq44nC8E5pjfb6-lKInk63yKdoPZq35z0', '2026-09-01 08:59:43.589933'),
('zkenk3diszga61a1pilmujwif3k2o10y', 'eyJpZCI6MX0:1wwCzz:dk4YWY7NjozdIW95b79NcfS5M3ZP440myZdO8qenz-Q', '2026-09-01 06:08:35.343353');

--
-- Constraints for dumped tables
--

--
-- Constraints for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Constraints for table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Constraints for table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  ADD CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `currencyapp_tbl_currency`
--
ALTER TABLE `currencyapp_tbl_currency`
  ADD CONSTRAINT `currencyApp_tbl_curr_user_id_id_8398c6c3_fk_currencyA` FOREIGN KEY (`user_id_id`) REFERENCES `currencyapp_tbl_user` (`id`);

--
-- Constraints for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  ADD CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
