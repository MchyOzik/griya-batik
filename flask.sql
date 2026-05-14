CREATE TABLE orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nama VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(20),
    alamat TEXT,
    produk VARCHAR(100),
    jumlah INT,
    harga INT,
    total INT,
    payment VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);