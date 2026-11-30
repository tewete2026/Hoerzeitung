/*M!999999\- enable the sandbox mode */ 
-- MariaDB dump 10.19-11.8.6-MariaDB, for debian-linux-gnu (x86_64),
--
-- Host: localhost    Database: nhz
-- ------------------------------------------------------
-- Server version	11.8.6-MariaDB-5ubuntu0.1 from Ubuntu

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
-- Table structure for table `tUser`
--

DROP TABLE IF EXISTS `tUser`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `tUser` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `pnr` smallint(5) unsigned NOT NULL DEFAULT 0 COMMENT 'Persönliche Nummer',
  `seclevel` smallint(5) unsigned NOT NULL DEFAULT 0 COMMENT 'Berechtigungs Ebene',
  `pnrcreate` smallint(5) unsigned NOT NULL DEFAULT 0 COMMENT 'Persönliche Konto Nummer erstellt',
  `histid` int(11) DEFAULT NULL COMMENT 'ID zu tHistory',
  `freecode` varchar(20) NOT NULL COMMENT 'Freischaltcode',
  `lastname` varchar(20) COMMENT 'Nachname',
  `prename` varchar(20) COMMENT 'Vorname',
  `team` smallint unsigned COMMENT 'Nummer des durchführenden Teams',
  `active` bit(1) NOT NULL DEFAULT b'1' COMMENT 'Ist der Freischaltcode aktiv (1=J/0=N)',
  `guest` bit(1) NOT NULL DEFAULT b'0' COMMENT 'Ist der Freischaltcode ein Gast (1=J/0=N)',
  `createDate` date NOT NULL DEFAULT curdate() COMMENT 'Erstellungs Datum',
  `lastActive` date DEFAULT NULL COMMENT 'Letztes Datum Aktivität',
  `lastVersion` int(10) unsigned DEFAULT 0 COMMENT 'Letzte Version, die der User gelesen hat',
  PRIMARY KEY (`id`),
  UNIQUE KEY `pnr` (`pnr`),
  UNIQUE KEY `freecode` (`freecode`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
INSERT INTO `tUser`(pnr,seclevel,histid,freecode,guest) VALUES 
(1,4,1,'4AQPW-LVB1-9E24-B7CG',0),
(2,0,1,'0GAST-ABCD-ABCD-ABCD',1);
INSERT INTO `tUser`(seclevel,histid,freecode,active,guest,pnr,pnrcreate,prename,lastname) VALUES
(3,2,'3OAXP-P21L-J4LW-BW2O',1,0,3,1,'Kathrin','Oehme');
INSERT INTO `tUser`(seclevel,histid,freecode,active,guest,team,pnr,pnrcreate,prename,lastname) VALUES
(3,2,'39HK1-P37U-ERU8-WU9V',1,0,4,4,1,'Peter','Geuckes'),
(2,3,'27Y1G-OVN8-NK9E-NATJ',1,0,1,5,1,'Thomas','Klueß'),
(2,3,'24MN5-C6GW-2ENZ-C61E',1,0,2,6,1,'Ditmar','Rapp'),
(2,3,'29TV7-5RCU-V9ZM-FVYC',1,0,3,7,1,'Thomas','Düßler'),
(1,4,'1IBFL-SBMZ-5I78-TUDY',1,0,1,8,1,'Juliane','Boll'),
(1,4,'1QREJ-E8RX-GRN6-8C7Q',1,0,1,9,1,'Emily','Brack'),
(1,4,'19XS2-2XDN-1BZS-OVW8',1,0,1,10,1,'Dorit','Clysters'),
(1,4,'1AO3S-ZVSA-XIUP-9MBD',1,0,4,11,1,'Benno','Freidling'),
(1,4,'11423-27JV-8WHJ-3EHW',1,0,2,12,1,'Andreas','Heitmann'),
(1,4,'1DC6X-CXOL-AU16-SPT1',1,0,4,13,1,'Thea','Hufschmidt'),
(1,4,'1U64B-PE16-SA6T-ON3F',1,0,2,14,1,'Horst','Lüdecke'),
(1,4,'1KY4Z-JMBE-LDVG-L3Z8',1,0,3,15,1,'Christina','Pitz'),
(1,4,'19FZH-GFDZ-ZPXG-XZ5V',1,0,1,16,1,'Tom','Petersen'),
(1,4,'17MYG-N6GI-YBXE-F5ED',1,0,3,17,1,'Ariane','Reiber'),
(1,5,'1Z2SM-6DSQ-JSUP-YT21',1,0,2,18,1,'Doris','Ruhrig'),
(1,5,'1BA7N-KV53-M1LE-IUS2',1,0,4,19,1,'Thomas','Wachler-Thomsen');
INSERT INTO `tUser`(seclevel,histid,freecode,active,guest,pnr,pnrcreate) VALUES
(1,5,'1C7N4-I9D4-D3Q5-8IG6',1,0,20,1),
(1,5,'1I9FE-GAE3-G2X3-LFEK',1,0,21,1),
(1,5,'1WX9M-379I-HW95-WS2X',1,0,22,1),
(0,6,'0C145-C5UI-YD72-NKQ1',1,0,23,1),
(0,6,'05KYW-IP8B-G3YD-ELPO',1,0,24,1),
(0,6,'0ZYP4-JUYT-KFWT-ZJO9',1,0,25,1),
(0,6,'064MX-XALC-YTVW-FWM3',1,0,26,1),
(0,6,'0K9RC-KSON-QUEG-RO12',1,0,27,1),
(0,6,'0WEH4-6NRW-84JB-T53N',1,0,28,1),
(0,6,'0MF4Z-C2KJ-Y6XU-W4SK',1,0,29,1),
(0,6,'0BK7S-LVAQ-4T7G-NSYX',1,0,30,1),
(0,6,'0PRHO-WL95-N7CQ-9KNW',1,0,31,1),
(0,6,'0FOAZ-O62N-1TQ6-P5J1',1,0,32,1),
(0,7,'0OGFI-PNCL-VEBK-GYWD',1,0,33,1),
(0,7,'0JHTU-1WRU-DO8K-V3JZ',1,0,34,1),
(0,7,'0AT9Z-IWQG-PVMQ-HTIW',1,0,35,1),
(0,7,'0NFZ5-2P9H-1H5I-FSLW',1,0,36,1),
(0,7,'0FG5P-DZ8L-DLJY-8T6C',1,0,37,1),
(0,7,'0TDSX-XHN9-P6TC-ELQH',1,0,38,1),
(0,7,'0AM8L-W5XI-GHF6-HJKT',1,0,39,1),
(0,7,'0ZBYF-R2O4-Y7LG-9DNG',1,0,40,1),
(0,7,'0BX5Y-8QZ6-1JQ6-2N7Q',1,0,41,1),
(0,7,'0F3AP-XWOC-QH8V-C6QH',1,0,42,1),
(0,8,'0VIOT-LJZU-9WEN-JXYD',1,0,43,1),
(0,8,'0VI6K-34M6-2BRX-CAGE',1,0,44,1),
(0,8,'0TQ2N-GZDI-PC8K-89OT',1,0,45,1),
(0,8,'0BJGX-LUMN-4UP3-U9KC',1,0,46,1),
(0,8,'0N9L4-SU74-N8EB-1JA6',1,0,47,1),
(0,8,'0TWIL-E9CG-2Z5X-ZC8H',1,0,48,1),
(0,8,'02XRL-CPZM-UB7R-XB19',1,0,49,1),
(0,8,'0QSG6-8S6B-NZ78-4DY9',1,0,50,1),
(0,8,'02Y91-OX2H-YTL7-1CR5',1,0,51,1),
(0,8,'0AI4N-XQWN-QDVK-WPDO',1,0,52,1);
INSERT INTO `tUser`(seclevel,histid,freecode,active,guest,team,pnr,pnrcreate,prename,lastname) VALUES
(2,9,'2V4ZG-CXK9-CP3J-OCPS',1,0,3,53,1,'Angela','Fentner');
INSERT INTO `tUser`(seclevel,histid,freecode,active,guest,pnr,pnrcreate) VALUES
(1,10,'15EHK-GPA1-4HZ1-3L2W',1,0,54,7),
(1,11,'1I43A-UMIB-DYNF-I1UT',1,0,55,1);
/*!40101 SET character_set_client = @saved_cs_client */;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*M!100616 SET NOTE_VERBOSITY=@OLD_NOTE_VERBOSITY */;

-- Dump completed on 2026-09-03 18:55:23
