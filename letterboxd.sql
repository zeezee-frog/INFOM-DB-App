# ************************************************************
# Sequel Ace SQL dump
# Version 20117
#
# https://sequel-ace.com/
# https://github.com/Sequel-Ace/Sequel-Ace
#
# Host: 127.0.0.1 (MySQL 26.7.0)
# Database: letterboxd
# Generation Time: 2026-12-01 04:56:46 +0000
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
) ENGINE=InnoDB AUTO_INCREMENT=20 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

LOCK TABLES `Actors` WRITE;
/*!40000 ALTER TABLE `Actors` DISABLE KEYS */;

INSERT INTO `Actors` (`ActorID`, `Name`, `Nationality`, `Birthdate`, `Gender`)
VALUES
	(1,'Jesse Eisenberg','Polish-American','1983-10-05','M'),
	(2,'Andrew Garfield','English-American','1983-08-20','M'),
	(3,'Colin Farrel','Irish','1976-05-31','M'),
	(4,'Justin H. Min','American','1990-06-20','M'),
	(5,'George Clooney','American','1961-05-06','M'),
	(6,'Brad Pitt','American','1963-12-18','M'),
	(7,'Ryan Gosling','Canadian','1980-11-12','M'),
	(8,'Sandra Huller','German','1978-04-30','F'),
	(9,'Matt Damon','American','1970-10-08','M'),
	(10,'Tom Holland','British','1996-06-01','M'),
	(11,'Julia Garner','American','1994-02-01','F'),
	(12,'Josh Brolin','American','1968-02-12','M'),
	(13,'Leonardo DiCaprio','American','1974-11-11','M'),
	(14,'Emily Blunt','British','1983-02-23','F'),
	(15,'Cillian Murphy','Irish','1976-05-25','M'),
	(16,'Christian Bale','British (Welsh)','1974-01-30','M'),
	(17,'Heath Ledger','Australian','1979-04-04','M'),
	(18,'Margot Robbie','Australian','1990-07-02','F');

/*!40000 ALTER TABLE `Actors` ENABLE KEYS */;
UNLOCK TABLES;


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
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

LOCK TABLES `Awards` WRITE;
/*!40000 ALTER TABLE `Awards` DISABLE KEYS */;

INSERT INTO `Awards` (`AwardID`, `AwardCategory`, `AwardType`, `Organization`, `Year`, `RecipientActorID`, `RecipientMovieID`, `AssociatedMovieID`)
VALUES
	(1,'Alfred P. Sloan Feature Film Prize','Festival','Sundance',2022,NULL,1,NULL),
	(2,'Best Actor','Critics','New York Film Critics Circle',2022,3,NULL,1),
	(3,'Best Supporting Actor','Critics','Los Angeles Film Critics Association',2008,17,NULL,11),
	(4,'Best Supporting Actor','Industry','Oscars ',2020,6,NULL,8),
	(5,'Best Motion Picture - Musical or Comedy','Industry','Golden Globe Awards',2020,NULL,8,NULL),
	(6,'Best Supporting Actor','Industry','Golden Globe Awards',2020,6,NULL,8),
	(7,'Fanheart3 Award','Audience','Venice International Film Festival',2024,5,NULL,3),
	(8,'Best Picture','Critics','Critics Choice Awards',2024,NULL,10,NULL),
	(9,'Best Picture','Industry','Oscars',2024,NULL,10,NULL),
	(10,'Best Actor','Industry','Oscars',2024,15,NULL,10),
	(11,'Cinematic and Box Office Achievement','Industry','Golden Globe Awards',2024,NULL,7,NULL),
	(12,'Best Original Song','Industry','Golden Globe Awards',2024,NULL,7,NULL);

/*!40000 ALTER TABLE `Awards` ENABLE KEYS */;
UNLOCK TABLES;


# Dump of table Casts
# ------------------------------------------------------------

DROP TABLE IF EXISTS `Casts`;

CREATE TABLE `Casts` (
  `CastID` int NOT NULL AUTO_INCREMENT,
  `MovieID` int DEFAULT NULL,
  `ActorID` int DEFAULT NULL,
  `CharacterName` text,
  `RoleType` text,
  PRIMARY KEY (`CastID`),
  KEY `casts_ibfk_1` (`MovieID`),
  KEY `casts_ibfk_2` (`ActorID`),
  CONSTRAINT `casts_ibfk_1` FOREIGN KEY (`MovieID`) REFERENCES `Movies` (`MovieID`) ON DELETE CASCADE,
  CONSTRAINT `casts_ibfk_2` FOREIGN KEY (`ActorID`) REFERENCES `Actors` (`ActorID`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=25 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

LOCK TABLES `Casts` WRITE;
/*!40000 ALTER TABLE `Casts` DISABLE KEYS */;

INSERT INTO `Casts` (`CastID`, `MovieID`, `ActorID`, `CharacterName`, `RoleType`)
VALUES
	(1,12,1,'Mark Zuckerberg','Leading'),
	(2,12,2,'Eduardo Saverin','Supporting'),
	(3,1,3,'Jake','Leading'),
	(4,1,4,'Yang','Supporting'),
	(5,3,5,'Jack','Leading'),
	(6,3,6,'Nick','Supporting'),
	(7,2,7,'Ryland Grace','Main'),
	(8,2,8,'Eva Stratt','Supporting'),
	(9,4,9,'Odysseus','Leading'),
	(10,4,10,'Telemachus','Supporting'),
	(11,5,5,'Danny Ocean','Leading'),
	(12,5,6,'Rusty Ryan','Supporting'),
	(13,6,11,'Justine Gandy','Leading'),
	(14,6,12,'Archer Graff','Supporting'),
	(15,8,13,'Rick Dalton','Leading'),
	(16,9,7,'Colt Seavers','Leading'),
	(17,9,14,'Jody Moreno','Supporting'),
	(18,10,15,'J. Robert Oppenheimer','Leading'),
	(19,10,14,'Kitty Oppenheimer','Supporting'),
	(20,11,16,'Bruce Wayne','Leading'),
	(21,11,17,'The Joker','Supporting'),
	(22,7,18,'Barbie','Leading'),
	(23,7,7,'Ken','Supporting'),
	(24,8,6,'Cliff Booth','Supporting');

/*!40000 ALTER TABLE `Casts` ENABLE KEYS */;
UNLOCK TABLES;


# Dump of table Movies
# ------------------------------------------------------------

DROP TABLE IF EXISTS `Movies`;

CREATE TABLE `Movies` (
  `MovieID` int NOT NULL AUTO_INCREMENT,
  `Title` text,
  `ReleaseDate` date DEFAULT NULL,
  `ProductionStudio` text,
  `Budget` decimal(15,2) DEFAULT NULL,
  `Earnings` decimal(15,2) DEFAULT NULL,
  `AgeRating` text,
  `Runtime` int DEFAULT NULL,
  `Genre` text,
  PRIMARY KEY (`MovieID`)
) ENGINE=InnoDB AUTO_INCREMENT=15 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

LOCK TABLES `Movies` WRITE;
/*!40000 ALTER TABLE `Movies` DISABLE KEYS */;

INSERT INTO `Movies` (`MovieID`, `Title`, `ReleaseDate`, `ProductionStudio`, `Budget`, `Earnings`, `AgeRating`, `Runtime`, `Genre`)
VALUES
	(1,'After Yang','2021-07-08','A24',20000000.00,748023.00,'PG',99,'Drama'),
	(2,'Project Hail Mary','2026-03-09','Amazon MGM',200000000.00,684451526.00,'PG-13',156,'Sci-Fi'),
	(3,'Wolfs','2024-09-27','Apple Originals',200000000.00,738572693.00,'R',108,'Comedy'),
	(4,'The Odyssey','2026-07-17','Universal Studios',250000000.00,1799231435.00,'R',172,'Action'),
	(5,'Ocean\'s Eleven','2001-12-07','Warner Bros',85000000.00,450915510.00,'PG-13',116,'Thriller'),
	(6,'Weapons','2025-08-08','New Line Cinema',38000000.00,270072492.00,'R',128,'Horror'),
	(7,'Barbie','2023-07-21','Warner Bros.',128000000.00,1447138421.00,'PG-13',114,'Adventure'),
	(8,'Once Upon A Time In...Hollywood','2023-07-26','Columbias Pictures',90000000.00,409736746.00,'R',161,'Comedy'),
	(9,'The Fall Guy','2024-05-03','87North',130000000.00,181073291.00,'PG-13',126,'Action'),
	(10,'Oppenheimer','2023-07-21','Universal Studios',100000000.00,975811333.00,'R',180,'Biography'),
	(11,'The Dark Knight','2008-07-18','Warner Bros.',185000000.00,1008480529.00,'PG-13',152,'Thriller'),
	(12,'The Social Network','2010-10-01','Columbias Pictures',40000000.00,224900000.00,'PG',102,'Biography');

/*!40000 ALTER TABLE `Movies` ENABLE KEYS */;
UNLOCK TABLES;



/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;
/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
