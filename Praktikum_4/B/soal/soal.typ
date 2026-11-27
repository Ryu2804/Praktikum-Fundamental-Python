// ============================================================
// Soal Competitive Programming
// Judul: Flower in a Hurricane
// ============================================================

#set page(
  paper: "a4",
  margin: (
    top: 1.8cm,
    bottom: 1.8cm,
    left: 2.2cm,
    right: 2.2cm,
  ),
  numbering: "1",
)

#set text(
  font: ("Libertinus Serif", "Linux Libertine"),
  size: 11pt,
  lang: "id",
)

#set par(
  justify: true,
  leading: 0.65em,
)

#set heading(numbering: none)

// ============================================================
// Konfigurasi soal
// ============================================================

#let judul-soal = "B - Flower in a Hurricane"
#let batas-waktu = "1s"
#let batas-memori = "256 MB"


// ============================================================
// Komponen judul bagian
// ============================================================

#let judul-bagian(isi) = [
  #v(0.85em)

  #text(
    size: 13pt,
    weight: "bold",
    isi,
  )

  #v(0.3em)
]


// ============================================================
// Komponen contoh masukan dan keluaran
// ============================================================

#let contoh(masukan, keluaran) = [
  #text(weight: "bold")[Input]

  #block(
    width: 100%,
    inset: 9pt,
    radius: 2pt,
    fill: rgb("#f2f2f2"),
    stroke: 0.6pt + rgb("#aaaaaa"),
    [
      #raw(masukan, block: true)
    ],
  )

  #v(0.5em)

  #text(weight: "bold")[Output]

  #block(
    width: 100%,
    inset: 9pt,
    radius: 2pt,
    fill: rgb("#f2f2f2"),
    stroke: 0.6pt + rgb("#aaaaaa"),
    [
      #raw(keluaran, block: true)
    ],
  )
]


// ============================================================
// Kepala soal
// ============================================================

#align(center)[
  #text(
    size: 20pt,
    weight: "bold",
    judul-soal,
  )

  #v(0.55em)

  #text(size: 10pt)[
    Author: RyZ
  ]

  #text(size: 10pt)[
    Time Limit: #batas-waktu
  ]

  #text(size: 10pt)[
    Memory Limit: #batas-memori
  ]

]


// ============================================================
// Deskripsi soal
// ============================================================

#judul-bagian[Deskripsi Soal]

#figure(
  image("image/image.png", width: 100%),
)

Selamat datang di _Vice City_, kota paling ramai di negara bagian
_Leonida_! Di sepanjang pesisir kota membentang _Ocean Drive_, sebuah
jalan lurus yang sangat panjang dari ujung barat hingga ujung timur.
Seluruh bangunan yang menerima kiriman berdiri di sepanjang jalan ini.
Posisi setiap bangunan dinyatakan sebagai sebuah bilangan bulat yang
diukur dari Menara Mercusuar _Vice Beach_: posisi negatif berarti
bangunan berada di sebelah barat mercusuar, sedangkan posisi positif
berarti bangunan berada di sebelah timur mercusuar. Tidak ada dua
bangunan yang berdiri pada posisi yang sama.

Supaya pengiriman tidak kacau di tengah hiruk-pikuk kota, perusahaan
ekspedisi _Geng Ambrosia_ mendirikan $K$ buah posko paket di sepanjang
_Ocean Drive_. Posko ke-$i$ terletak pada posisi $C_i$, dan posko-posko
tersebut dinomori dari barat ke timur. Setiap penghuni bangunan yang
ingin menerima paket wajib mendaftarkan alamatnya ke *tepat satu*
posko, yaitu posko yang *paling dekat* dengan bangunannya. Jika ada dua
posko yang sama dekatnya, penghuni tersebut mendaftar ke posko dengan
*nomor yang lebih kecil*. Setiap posko menyimpan sebuah buku daftar yang
berisi posisi bangunan yang terdaftar di sana, ditulis sesuai urutan
pendaftaran (*tidak harus terurut*).

CJ baru saja bekerja sebagai kurir _Geng Ambrosia_. Setiap hari ia
menerima $Q$ paket, dan setiap paket hanya bertuliskan posisi bangunan
tujuan $X$. Karena jalanan _Vice City_ penuh kemacetan dan kejar-kejaran
polisi, CJ tidak mau bolak-balik dan punya kebiasaan sendiri:

+ Ia mendatangi posko yang paling dekat dengan posisi $X$. Jika ada dua
  posko yang sama dekatnya, ia memilih posko dengan nomor lebih kecil.
+ Di posko tersebut, ia membuka buku daftar dan memeriksa alamat satu
  per satu dari halaman pertama hingga menemukan bangunan pada posisi
  $X$.

Karena aturan pendaftaran di atas, CJ yakin bahwa jika bangunan tujuan
memang terdaftar, bangunan itu pasti tercatat di posko yang ia datangi.
Jika bangunan pada posisi $X$ tidak ada di buku daftar posko tersebut,
berarti paket tersebut *salah alamat*. Paket salah alamat tidak boleh
dibawa pulang (siapa tahu isinya barang mencurigakan), melainkan harus
dititipkan di posko yang baru saja ia datangi agar bisa diambil kembali
oleh pengirim.

Setiap malam, bos Awi meminta laporan dari CJ. Untuk setiap paket, sang
bos ingin tahu posko mana yang didatangi CJ. Jika bangunan tujuan
ditemukan, sang bos juga ingin tahu urutan ke berapa bangunan tersebut
tercatat di buku daftar posko itu.

Karena jumlah posko dan paketnya sangat banyak, CJ tidak sanggup
mengecek jarak ke setiap posko satu per satu untuk setiap paket.
Bantulah CJ menyusun laporan tersebut dengan cepat!


// ============================================================
// Input
// ============================================================

#judul-bagian[Input]

Baris pertama berisi sebuah bilangan bulat $K$ yang menyatakan
banyaknya posko paket.

Kemudian, untuk setiap posko ke-$i$ (dengan $i = 1, 2, dots, K$),
diberikan dua baris:

- Baris pertama berisi dua bilangan bulat $C_i$ dan $M_i$ yang
  menyatakan posisi posko dan banyaknya bangunan yang terdaftar di posko
  tersebut.
- Baris kedua berisi $M_i$ bilangan bulat
  $A_(i,1), A_(i,2), dots, A_(i,M_i)$ yang menyatakan posisi bangunan
  sesuai urutan di buku daftar.

Baris berikutnya berisi sebuah bilangan bulat $Q$ yang menyatakan
banyaknya paket.

Masing-masing dari $Q$ baris berikutnya berisi sebuah bilangan bulat
$X$ yang menyatakan posisi bangunan tujuan paket.


// ============================================================
// Output
// ============================================================

#judul-bagian[Output]

Untuk setiap paket, cetak satu baris:

- Jika bangunan tujuan ditemukan, cetak dua bilangan bulat $p$ dan $k$
  yang dipisahkan oleh satu spasi, dengan $p$ adalah nomor posko yang
  didatangi dan $k$ adalah urutan bangunan tersebut di buku daftar
  posko.
- Jika bangunan tujuan tidak ditemukan, cetak `Ora Ketemu Cak!` diikuti
  satu spasi dan sebuah bilangan bulat $p$, yaitu nomor posko tempat
  paket tersebut dititipkan.

Nomor posko dan urutan di buku daftar dimulai dari $1$.


// ============================================================
// Batasan
// ============================================================

#judul-bagian[Batasan]

- $1 <= K <= 10^5$
- $1 <= M_i <= 10^3$
- $M_1 + M_2 + dots + M_K <= 10^6$
- $1 <= Q <= 10^5$
- $-10^9 <= C_i, A_(i,j), X <= 10^9$
- $C_1 < C_2 < dots < C_K$
- Seluruh nilai $A_(i,j)$ berbeda satu sama lain.
- Setiap bangunan terdaftar di posko yang paling dekat dengannya. Jika
  terdapat dua posko yang sama dekatnya, bangunan tersebut terdaftar di
  posko dengan nomor lebih kecil.


// ============================================================
// Contoh 1
// ============================================================

#judul-bagian[Contoh 1]

#contoh(
  "3
10 4
8 9 11 12
30 5
27 28 31 32 35
50 3
48 49 51
4
9
32
20
51",
  "1 2
2 4
Ora Ketemu Cak! 1
3 3",
)

#judul-bagian[Penjelasan Contoh 1]

Terdapat tiga posko, masing-masing pada posisi $10$, $30$, dan $50$.

- Paket untuk posisi $9$: posko terdekat adalah posko 1 (posisi $10$).
  Bangunan pada posisi $9$ tercatat sebagai urutan ke-$2$ di buku daftar
  posko 1.
- Paket untuk posisi $32$: posko terdekat adalah posko 2 (posisi $30$).
  Bangunan pada posisi $32$ tercatat sebagai urutan ke-$4$.
- Paket untuk posisi $20$: jaraknya ke posko 1 dan posko 2 sama-sama
  $10$, sehingga CJ memilih posko 1. Tidak ada bangunan pada posisi $20$
  di buku daftar posko 1, sehingga paket tersebut salah alamat dan
  dititipkan di posko 1.
- Paket untuk posisi $51$: posko terdekat adalah posko 3 (posisi $50$).
  Bangunan pada posisi $51$ tercatat sebagai urutan ke-$3$.


// ============================================================
// Contoh 2
// ============================================================

#judul-bagian[Contoh 2]

#contoh(
  "2
0 2
-3 5
10 2
12 6
4
5
6
-100
100",
  "1 2
2 2
Ora Ketemu Cak! 1
Ora Ketemu Cak! 2",
)

#judul-bagian[Penjelasan Contoh 2]

Bangunan pada posisi $5$ berjarak sama, yaitu $5$, ke posko 1 (posisi
$0$) dan posko 2 (posisi $10$). Karena itu, bangunan tersebut terdaftar
di posko 1, dan CJ pun mencarinya di posko 1. Bangunan ini tercatat
sebagai urutan ke-$2$.

Bangunan pada posisi $6$ lebih dekat ke posko 2, dan tercatat sebagai
urutan ke-$2$ di buku daftar posko 2.

Paket untuk posisi $-100$ dibawa ke posko 1, sedangkan paket untuk
posisi $100$ dibawa ke posko 2. Keduanya tidak tercatat di buku daftar
posko masing-masing, sehingga keduanya salah alamat. Paket pertama
dititipkan di posko 1 dan paket kedua dititipkan di posko 2.



// ============================================================
// English Translation
// ============================================================

#pagebreak()
#set text(lang: "en")
#counter(figure.where(kind: image)).update(0)

#align(center)[
  #text(
    size: 20pt,
    weight: "bold",
    judul-soal,
  )

  #v(0.55em)

  #text(size: 10pt)[
    Author: RyZ
  ]

  #text(size: 10pt)[
    Time Limit: #batas-waktu
  ]

  #text(size: 10pt)[
    Memory Limit: #batas-memori
  ]

]

#judul-bagian[Problem Description]

#figure(
  image("image/image.png", width: 100%),
)

Welcome to _Vice City_, the busiest city in the state of _Leonida_!
Along the city's coastline stretches _Ocean Drive_, a very long straight
road running from the far west to the far east. Every building that
receives deliveries stands along this road. The position of each
building is an integer measured from the _Vice Beach_ Lighthouse: a
negative position means the building is west of the lighthouse, while a
positive position means it is east of the lighthouse. No two buildings
stand at the same position.

To keep deliveries from turning into chaos amid the city's hustle, the
courier company _Geng Ambrosia_ has set up $K$ parcel posts along
_Ocean Drive_. Post $i$ is located at position $C_i$, and the posts are
numbered from west to east. Every resident who wants to receive parcels
must register their address at *exactly one* post, namely the post
*closest* to their building. If two posts are equally close, the
resident registers at the post with the *smaller number*. Each post
keeps a register book listing the positions of the buildings registered
there, written in the order they registered (*not necessarily sorted*).

CJ has just started working as a courier for _Geng Ambrosia_. Every day
he receives $Q$ parcels, and each parcel only has the destination
building's position $X$ written on it. Since the streets of _Vice City_
are full of traffic jams and police chases, CJ refuses to go back and
forth and has his own routine:

+ He goes to the post closest to position $X$. If two posts are equally
  close, he picks the post with the smaller number.
+ At that post, he opens the register book and checks the addresses one
  by one from the first page until he finds the building at position
  $X$.

Because of the registration rule above, CJ is sure that if the
destination building is registered at all, it must be recorded at the
post he visits. If the building at position $X$ is not in that post's
register book, the parcel is *misaddressed*. A misaddressed parcel must
not be taken home (who knows, it might contain something suspicious);
instead, it must be left at the post he just visited so the sender can
pick it up again.

Every night, the boss Awi asks CJ for a report. For each parcel, the
boss wants to know which post CJ visited. If the destination building
was found, the boss also wants to know at which position that building
is recorded in the post's register book.

Since there are so many posts and parcels, CJ cannot afford to check the
distance to every single post for each parcel. Help CJ put together the
report quickly!

#judul-bagian[Input]

The first line contains an integer $K$, the number of parcel posts.

Then, for each post $i$ ($i = 1, 2, dots, K$), two lines are given:

- The first line contains two integers $C_i$ and $M_i$, the position of
  the post and the number of buildings registered there.
- The second line contains $M_i$ integers
  $A_(i,1), A_(i,2), dots, A_(i,M_i)$, the positions of the buildings in
  register book order.

The next line contains an integer $Q$, the number of parcels.

Each of the next $Q$ lines contains an integer $X$, the destination
building's position.

#judul-bagian[Output]

For each parcel, print one line:

- If the destination building is found, print two integers $p$ and $k$
  separated by a single space, where $p$ is the number of the visited
  post and $k$ is the building's position in that post's register book.
- If the destination building is not found, print `Ora Ketemu Cak!`
  followed by a single space and an integer $p$, the number of the post
  where the parcel is left.

Post numbers and register book positions start from $1$. Print the
message exactly as written (in Indonesian).

#judul-bagian[Constraints]

- $1 <= K <= 10^5$
- $1 <= M_i <= 10^3$
- $M_1 + M_2 + dots + M_K <= 10^6$
- $1 <= Q <= 10^5$
- $-10^9 <= C_i, A_(i,j), X <= 10^9$
- $C_1 < C_2 < dots < C_K$
- All values $A_(i,j)$ are pairwise distinct.
- Every building is registered at the post closest to it. If two posts
  are equally close, the building is registered at the post with the
  smaller number.

#judul-bagian[Example 1]

#contoh(
  "3
10 4
8 9 11 12
30 5
27 28 31 32 35
50 3
48 49 51
4
9
32
20
51",
  "1 2
2 4
Ora Ketemu Cak! 1
3 3",
)

#judul-bagian[Explanation of Example 1]

There are three posts, at positions $10$, $30$, and $50$.

- Parcel for position $9$: the closest post is post 1 (position $10$).
  The building at position $9$ is recorded at position $2$ in post 1's
  register book.
- Parcel for position $32$: the closest post is post 2 (position $30$).
  The building at position $32$ is recorded at position $4$.
- Parcel for position $20$: its distance to post 1 and post 2 is $10$ in
  both cases, so CJ picks post 1. There is no building at position $20$
  in post 1's register book, so the parcel is misaddressed and left at
  post 1.
- Parcel for position $51$: the closest post is post 3 (position $50$).
  The building at position $51$ is recorded at position $3$.

#judul-bagian[Example 2]

#contoh(
  "2
0 2
-3 5
10 2
12 6
4
5
6
-100
100",
  "1 2
2 2
Ora Ketemu Cak! 1
Ora Ketemu Cak! 2",
)

#judul-bagian[Explanation of Example 2]

The building at position $5$ is equally far, at distance $5$, from
post 1 (position $0$) and post 2 (position $10$). Therefore, it is
registered at post 1, and CJ looks for it at post 1. This building is
recorded at position $2$.

The building at position $6$ is closer to post 2, and is recorded at
position $2$ in post 2's register book.

The parcel for position $-100$ goes to post 1, while the parcel for
position $100$ goes to post 2. Neither is recorded in its post's
register book, so both are misaddressed. The first parcel is left at
post 1 and the second at post 2.
