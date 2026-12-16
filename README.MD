Nama    =Ari Dwi Syahputra

NIM     =250403010052

analisis 1

Di BST, nilai yang lebih kecil selalu ada di kiri dan yang lebih besar ada di kanan. In-order membaca dengan urutan kiri, node, kanan, jadi nilai kecil dibaca lebih dulu, lalu nilai tengah, lalu nilai besar. Letak setiap nilai ditentukan oleh besar kecilnya, bukan oleh urutan masuknya, jadi hasilnya selalu terurut.

### Tugas 1
![Hasil Tugas 1](png/TUGAS_1.png)

analisis 2

Predecessor adalah nilai terbesar di subtree kiri. Nilai ini paling dekat di bawah simpul yang dihapus. Jika dipakai sebagai pengganti, semua nilai di kiri tetap lebih kecil atau sama dengannya, dan semua nilai di kanan tetap lebih besar. Hal yang sama berlaku untuk successor. Itu sebabnya memakai salah satu dari keduanya tidak merusak aturan BST.

### Tugas 2
![Hasil Tugas 2](png/TUGAS_2.png)

analisi 3 

AVL memang sedikit lebih cepat untuk mencari, tetapi lebih sering melakukan rotasi saat insert dan delete. Red-Black Tree lebih longgar sehingga rotasinya lebih sedikit dan penyeimbangannya lebih murah. Untuk penyimpanan umum yang sering menambah dan menghapus data, Red-Black Tree lebih efisien secara keseluruhan.

### Tugas 3
![Hasil Tugas 3](png/TUGAS_3.png)

## Hasil Unittest
![Hasil Unittest](png/RUNTEST.png)


