# ************************************************************
# Sequel Ace SQL dump
# Version 20117
#
# https://sequel-ace.com/
# https://github.com/Sequel-Ace/Sequel-Ace
#
# Host: 127.0.0.1 (MySQL 26.7.0)
# Database: letterboxd
# Generation Time: 2026-11-06 14:30:14 +0000
# ************************************************************


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
SET NAMES utf8mb4;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE='NO_AUTO_VALUE_ON_ZERO', SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;


# Dump of table Actors
# ------------------------------------------------------------

DROP TABLE IF EXISTS `Actors`;

CREATE TABLE `Actors` (
  `ActorID` int NOT NULL AUTO_INCREMENT,
  `Name` text,
  `Nationality` text,
  `Birthdate` date DEFAULT NULL,
  `Gender` text,
  PRIMARY KEY (`ActorID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;



# Dump of table Awards
# ------------------------------------------------------------

DROP TABLE IF EXISTS `Awards`;

CREATE TABLE `Awards` (
  `AwardID` int NOT NULL AUTO_INCREMENT,
  `AwardCategory` text,
  `AwardType` text,
  `Organization` text,
  `Year` int DEFAULT NULL,
  `RecipientActorID` int DEFAULT NULL,
  `RecipientMovieID` int DEFAULT NULL,
  `AssociatedMovieID` int DEFAULT NULL,
  PRIMARY KEY (`AwardID`),
  KEY `RecipientActorID` (`RecipientActorID`),
  KEY `RecipientMovieID` (`RecipientMovieID`),
  KEY `AssociatedMovieID` (`AssociatedMovieID`),
  CONSTRAINT `awards_ibfk_1` FOREIGN KEY (`RecipientActorID`) REFERENCES `Actors` (`ActorID`) ON DELETE CASCADE,
  CONSTRAINT `awards_ibfk_2` FOREIGN KEY (`RecipientMovieID`) REFERENCES `Movies` (`MovieID`) ON DELETE CASCADE,
  CONSTRAINT `awards_ibfk_3` FOREIGN KEY (`AssociatedMovieID`) REFERENCES `Movies` (`MovieID`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;



# Dump of table Casts
# ------------------------------------------------------------

# NOTE: Casts now has foreign keys with ON DELETE CASCADE, so deleting a movie or an actor also deletes their cast rows.
DROP TABLE IF EXISTS `Casts`;

CREATE TABLE `Casts` (
  `CastID` int NOT NULL AUTO_INCREMENT,
  `MovieID` int DEFAULT NULL,
  `ActorID` int DEFAULT NULL,
  `CharacterName` text,
  `RoleType` text,
  PRIMARY KEY (`CastID`),
  CONSTRAINT `casts_ibfk_1` FOREIGN KEY (`MovieID`) REFERENCES `Movies` (`MovieID`) ON DELETE CASCADE,
  CONSTRAINT `casts_ibfk_2` FOREIGN KEY (`ActorID`) REFERENCES `Actors` (`ActorID`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;



# Dump of table Movies
# ------------------------------------------------------------

DROP TABLE IF EXISTS `Movies`;

CREATE TABLE `Movies` (
  `MovieID` int NOT NULL AUTO_INCREMENT,
  `Title` text,
  `ReleaseDate` date DEFAULT NULL,
  `ProductionStudio` text,
  `Budget` DECIMAL(15, 2) NOT NULL DEFAULT 0.00,
  `Earnings` DECIMAL(15, 2) NOT NULL DEFAULT 0.00,
  `AgeRating` text,
  `Runtime` int DEFAULT NULL,
  `Genre` text,
  PRIMARY KEY (`MovieID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

LOCK TABLES `Movies` WRITE;
/*!40000 ALTER TABLE `Movies` DISABLE KEYS */;

# NOTE: the stray carriage return character was removed from every Genre value.
INSERT INTO `Movies` (`MovieID`, `Title`, `ReleaseDate`, `ProductionStudio`, `Budget`, `Earnings`, `AgeRating`, `Runtime`, `Genre`)
VALUES
	(1,'After Yang','2021-07-08','A24',20000000,748023,'PG',99,'Drama'),
	(2,'Project Hail Mary','2026-03-09','Amazon MGM',200000000,684451526,'PG-13',156,'Sci-Fi'),
	(3,'Wolfs','2024-09-27','Apple Originals',200000000,738572693,'R',108,'Comedy'),
	(4,'The Odyssey','2026-07-17','Universal Studios',250000000,1799231435,'R',172,'Action'),
	(5,'Ocean\'s Eleven','2001-12-07','Warner Bros',85000000,450915510,'PG-13',116,'Thriller'),
	(6,'Weapons','2025-08-08','New Line Cinema',38000000,270072492,'R',128,'Horror'),
	(8,'Once Upon A Time In...Hollywood','2023-07-26','Columbias Pictures',90000000,409736746,'R',161,'Comedy'),
	(9,'The Fall Guy','2024-05-03','87North',130000000,181073291,'PG-13',126,'Action'),
	(10,'Oppenheimer','2023-07-21','Universal Studios',100000000,975811333,'R',180,'Biography'),
	(11,'The Dark Knight','2008-07-18','Warner Bros.',185000000,1008480529,'PG-13',152,'Thriller');

/*!40000 ALTER TABLE `Movies` ENABLE KEYS */;
UNLOCK TABLES;



/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;
/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
