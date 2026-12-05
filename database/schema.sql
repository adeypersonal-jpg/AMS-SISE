-- SISE ADI MULTI SERVICE: skema MySQL / MariaDB
-- Pakai: mysql -u root -p < database/schema.sql   (atau impor lewat phpMyAdmin)
-- Waktu disimpan dalam UTC.
CREATE DATABASE IF NOT EXISTS sise CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE sise;

CREATE TABLE IF NOT EXISTS pengguna (
  id        INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
  username  VARCHAR(40)  NOT NULL UNIQUE,
  pin_hash  VARCHAR(255) NOT NULL,
  dibuat    DATETIME     NOT NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS permintaan (
  id       INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
  kode     CHAR(9)      NOT NULL UNIQUE,                       -- RQ-xxxxxx
  nama     VARCHAR(60)  NOT NULL,
  hp       VARCHAR(16)  NOT NULL,
  jenis    VARCHAR(60)  NOT NULL,
  keluhan  VARCHAR(600) NOT NULL,
  status   ENUM('Baru','Jadi gig','Tidak dilanjutkan') NOT NULL DEFAULT 'Baru',
  dibuat   DATETIME     NOT NULL,
  KEY idx_permintaan_status (status, dibuat)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS gig (
  id             INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
  kode           CHAR(9)      NOT NULL UNIQUE,                 -- SV-xxxxxx
  permintaan_id  INT UNSIGNED NOT NULL UNIQUE,
  nama           VARCHAR(60)  NOT NULL,
  hp             VARCHAR(16)  NOT NULL,
  jenis          VARCHAR(60)  NOT NULL,
  keluhan        VARCHAR(600) NOT NULL,
  tgl_req        DATETIME     NOT NULL,
  tgl_masuk      DATETIME     NOT NULL,
  status         ENUM('Barang Masuk','Pengecekan','Menunggu Persetujuan','Sedang Diperbaiki','Selesai','Sudah Diambil') NOT NULL DEFAULT 'Barang Masuk',
  kondisi        VARCHAR(500) NOT NULL DEFAULT '',
  riwayat        VARCHAR(500) NOT NULL DEFAULT '',
  diag           VARCHAR(500) NOT NULL DEFAULT '',
  solusi         VARCHAR(500) NOT NULL DEFAULT '',
  spare          VARCHAR(500) NOT NULL DEFAULT '',
  upah           INT UNSIGNED NOT NULL DEFAULT 0,
  biaya          INT UNSIGNED NOT NULL DEFAULT 0,
  est_pick       VARCHAR(80)  NOT NULL DEFAULT '',
  garansi        VARCHAR(300) NOT NULL DEFAULT '',
  metode         ENUM('Cash','Transfer') NULL,
  lunas          TINYINT(1)   NOT NULL DEFAULT 0,
  batal_alasan   VARCHAR(300) NULL,                           -- tidak dihapus, masuk arsip
  diubah         DATETIME     NOT NULL,
  CONSTRAINT fk_gig_permintaan FOREIGN KEY (permintaan_id) REFERENCES permintaan(id),
  KEY idx_gig_status (status)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS gig_riwayat (
  id      INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
  gig_id  INT UNSIGNED NOT NULL,
  status  VARCHAR(320) NOT NULL,
  waktu   DATETIME     NOT NULL,
  CONSTRAINT fk_riwayat_gig FOREIGN KEY (gig_id) REFERENCES gig(id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS log_aktivitas (
  id     BIGINT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
  waktu  DATETIME     NOT NULL,
  aktor  VARCHAR(40)  NOT NULL,
  aksi   TEXT         NOT NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS percobaan (
  id     BIGINT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
  kunci  VARCHAR(80) NOT NULL,
  waktu  DATETIME    NOT NULL,
  KEY idx_percobaan (kunci, waktu)
) ENGINE=InnoDB;
