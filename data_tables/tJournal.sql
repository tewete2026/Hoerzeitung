/*M!999999\- enable the sandbox mode */ 
-- MariaDB dump 10.19-11.8.3-MariaDB, for debian-linux-gnu (x86_64)
--
-- Host: localhost    Database: bv
-- ------------------------------------------------------
-- Server version	11.8.3-MariaDB-1build1 from Ubuntu

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*M!100616 SET @OLD_NOTE_VERBOSITY=@@NOTE_VERBOSITY, NOTE_VERBOSITY=0 */;

--
-- Table structure for table `tJournal`
--

/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
DROP TABLE IF EXISTS `tJournal`;
CREATE TABLE `tJournal` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `seclevel` smallint unsigned NOT NULL DEFAULT 0 COMMENT 'Berechtigungs Ebene',
  `pnr` smallint unsigned NOT NULL DEFAULT 0 COMMENT 'Persönliche Konto Nummer',
  `sequence` int(7) unsigned NOT NULL COMMENT 'Folge-Nummer des Albums',
  `supporter` varchar(50) NOT NULL COMMENT 'Techniker-vom-Dienst',
  `summary` text NOT NULL COMMENT 'Beschreibung des Beitrags',
  `team` smallint unsigned NOT NULL DEFAULT 0 COMMENT 'Nummer des durchführenden Teams',
  `media` varchar(255) COMMENT 'Medien Datei',
  `mediaPath` varchar(255) COMMENT 'Ursprungspfad zur Medien Datei',
  `duration` varchar(10) COMMENT 'Spiellänge der Medien Datei',
  `creationDate` datetime NOT NULL DEFAULT current_timestamp() COMMENT 'Anlage Datum',
  `publicationDate` datetime COMMENT 'Veröffentlichungs Datum',
  `state` smallint(3) unsigned NOT NULL DEFAULT 0 COMMENT 'Status: 0=angelegt 1=veröffentlicht',
  UNIQUE KEY `mediapath` (`mediaPath`, `media`),
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*M!100616 SET NOTE_VERBOSITY=@OLD_NOTE_VERBOSITY */;

-- Dump completed on 2026-05-16 18:40:45
