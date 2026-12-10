Nama    =Ari Dwi Syahputra

NIM     =250403010052

analisis 1

Di BST, nilai yang lebih kecil selalu ada di kiri dan yang lebih besar ada di kanan. In-order membaca dengan urutan kiri, node, kanan, jadi nilai kecil dibaca lebih dulu, lalu nilai tengah, lalu nilai besar. Letak setiap nilai ditentukan oleh besar kecilnya, bukan oleh urutan masuknya, jadi hasilnya selalu terurut.

analisis 2

Predecessor adalah nilai terbesar di subtree kiri. Nilai ini paling dekat di bawah simpul yang dihapus. Jika dipakai sebagai pengganti, semua nilai di kiri tetap lebih kecil atau sama dengannya, dan semua nilai di kanan tetap lebih besar. Hal yang sama berlaku untuk successor. Itu sebabnya memakai salah satu dari keduanya tidak merusak aturan BST.
