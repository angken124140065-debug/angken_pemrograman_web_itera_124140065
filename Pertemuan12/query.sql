-- Bagian 1 Nomor 1
-- Jalankan melalui psql
-- \i schema.sql
-- \i seed.sql

-- Bagian 1 Nomor 2
INSERT INTO mahasiswa (nim, nama)
VALUES ('124140065', 'Angken Muhatun Nufus');

INSERT INTO krs (mahasiswa_id, matkul_id, semester)
SELECT m.id, mk.id, 3
FROM mahasiswa m
CROSS JOIN matkul mk
WHERE m.nim = '124140065'
AND mk.id IN (1, 3, 4);

-- Bagian 1 Nomor 3
SELECT m.nim, m.nama AS nama_mahasiswa,
       mk.kode, mk.nama AS nama_matkul,
       mk.sks, k.semester
FROM krs k
JOIN mahasiswa m ON k.mahasiswa_id = m.id
JOIN matkul mk ON k.matkul_id = mk.id
WHERE k.semester = 3
ORDER BY m.nim, mk.kode;

-- Bagian 1 Nomor 4
SELECT m.nim, m.nama, SUM(mk.sks) AS total_sks
FROM mahasiswa m
JOIN krs k ON m.id = k.mahasiswa_id
JOIN matkul mk ON k.matkul_id = mk.id
GROUP BY m.nim, m.nama
HAVING SUM(mk.sks) > 6
ORDER BY total_sks DESC;
