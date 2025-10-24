-- MySQL dump 10.13  Distrib 8.0.43, for Win64 (x86_64)
--
-- Host: localhost    Database: snmdb
-- ------------------------------------------------------
-- Server version	8.0.43

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `file_data`
--

DROP TABLE IF EXISTS `file_data`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `file_data` (
  `fid` int unsigned NOT NULL AUTO_INCREMENT,
  `filename` varchar(20) NOT NULL,
  `filedata` longblob,
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  `added_by` int DEFAULT NULL,
  PRIMARY KEY (`fid`),
  KEY `added_by` (`added_by`),
  CONSTRAINT `file_data_ibfk_1` FOREIGN KEY (`added_by`) REFERENCES `user` (`userid`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `file_data`
--

LOCK TABLES `file_data` WRITE;
/*!40000 ALTER TABLE `file_data` DISABLE KEYS */;
INSERT INTO `file_data` VALUES (3,'login.html',_binary '<!DOCTYPE html>\r\n<html lang=\"en\">\r\n<head>\r\n  <meta charset=\"UTF-8\">\r\n  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">\r\n  <title>Login Page</title>\r\n  <style>\r\n    body {\r\n      font-family: Arial, sans-serif;\r\n      background-color: #f0f0f0;\r\n      display: flex;\r\n      justify-content: center;\r\n      align-items: center;\r\n      height: 100vh;\r\n      margin: 0;\r\n    }\r\n\r\n    .login-box {\r\n      background-color: white;\r\n      padding: 30px;\r\n      border-radius: 10px;\r\n      box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);\r\n      width: 300px;\r\n      text-align: center;\r\n    }\r\n\r\n    h2 {\r\n      margin-bottom: 20px;\r\n      color: #333;\r\n    }\r\n\r\n    input[type=\"text\"], input[type=\"password\"] {\r\n      width: 90%;\r\n      padding: 10px;\r\n      margin: 10px 0;\r\n      border: 1px solid #ccc;\r\n      border-radius: 5px;\r\n    }\r\n\r\n    button {\r\n      background-color: #4CAF50;\r\n      color: white;\r\n      border: none;\r\n      padding: 10px 20px;\r\n      border-radius: 5px;\r\n      cursor: pointer;\r\n    }\r\n\r\n    button:hover {\r\n      background-color: #45a049;\r\n    }\r\n  </style>\r\n</head>\r\n{% with messages = get_flashed_messages() %}\r\n  {% if messages %}\r\n    <div style=\"display: flex; justify-content: center; align-items: center; flex-direction: column; margin-top: 20px;\">\r\n      {% for message in messages %}\r\n        <div style=\"\r\n         background: linear-gradient(90deg, #4facfe, #00f2fe);\r\n          color: #ffffff;\r\n          width: 80%;\r\n          max-width: 450px;\r\n          padding: 14px 18px;\r\n          margin: 8px 0;\r\n          border-radius: 10px;\r\n          font-family: \'Segoe UI\', sans-serif;\r\n          font-size: 15px;\r\n          font-weight: 500;\r\n          letter-spacing: 0.3px;\r\n          text-align: center;\r\n          box-shadow: 0 4px 12px rgba(0,0,0,0.15);\r\n          transition: all 0.4s ease;\">\r\n          {{ message }}\r\n        </div>\r\n      {% endfor %}\r\n    </div>\r\n  {% endif %}\r\n{% endwith %}\r\n\r\n<body>\r\n\r\n  <div class=\"login-box\">\r\n    <h2>Login</h2>\r\n    <form method=\"post\">\r\n      <input type=\"text\" name=\"usermail\" placeholder=\"Useremail\" required><br>\r\n      <input type=\"password\" name=\"password\" placeholder=\"Password\" required><br>\r\n      <button type=\"submit\">Login</button>\r\n    </form>\r\n  </div>\r\n</body>\r\n</html>\r\n\r\n\r\n<!-- <!DOCTYPE html>\r\n<html lang=\"en\">\r\n<head>\r\n    <meta charset=\"UTF-8\">\r\n    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">\r\n    <title>Login Form</title>\r\n</head>\r\n<body>\r\n    <center>\r\n    <form method=\"post\">\r\n        <input type=\"email\" name=\"useremail\" placeholder=\"Enter User emailid\"/><br>\r\n        <input type=\"password\" name=\"password\" placeholder=\"Enter User password\"/><br>\r\n        <button>Submit</button><br>\r\n    </form></center>\r\n</body>\r\n</html> -->','2025-10-18 18:43:33',1);
/*!40000 ALTER TABLE `file_data` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `notesdata`
--

DROP TABLE IF EXISTS `notesdata`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `notesdata` (
  `notesid` int unsigned NOT NULL AUTO_INCREMENT,
  `title` varchar(50) NOT NULL,
  `description` longtext,
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  `added_by` int NOT NULL,
  PRIMARY KEY (`notesid`),
  KEY `added_by` (`added_by`),
  CONSTRAINT `notesdata_ibfk_1` FOREIGN KEY (`added_by`) REFERENCES `user` (`userid`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `notesdata`
--

LOCK TABLES `notesdata` WRITE;
/*!40000 ALTER TABLE `notesdata` DISABLE KEYS */;
INSERT INTO `notesdata` VALUES (1,'CODEGNAN','FROENTEND-HTML,CSS,JS,BOOTSTRAP,flask','2025-10-16 17:54:16',1),(2,'APTITUDE','NUMERIC,LOGICAL,arthematic','2025-10-16 17:54:57',1),(5,'Flask','Notepadddd','2025-10-21 18:57:23',1),(6,'Flask','Notepadddd','2025-10-21 19:01:40',1);
/*!40000 ALTER TABLE `notesdata` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `user`
--

DROP TABLE IF EXISTS `user`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `user` (
  `userid` int NOT NULL AUTO_INCREMENT,
  `username` varchar(30) NOT NULL,
  `usermail` varchar(50) NOT NULL,
  `password` varchar(10) NOT NULL,
  PRIMARY KEY (`userid`),
  UNIQUE KEY `usermail` (`usermail`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `user`
--

LOCK TABLES `user` WRITE;
/*!40000 ALTER TABLE `user` DISABLE KEYS */;
INSERT INTO `user` VALUES (1,'ais','plaishwarya2003@gmail.com','123');
/*!40000 ALTER TABLE `user` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-10-24 18:52:20
