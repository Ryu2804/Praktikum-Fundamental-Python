#set page(
  paper: "a4",
  margin: (x: 2cm, y: 2.5cm),
  footer: context align(center, text(fill: rgb("718096"), size: 9pt)[Halaman #counter(page).display()])
)

#set text(
  size: 11pt,
  lang: "id"
)

#set par(justify: true, leading: 0.6em)

// Codeforces Header Layout
#align(center)[
  #text(size: 18pt, weight: "bold")[Urutan Sebelum Kabut]
  
  #v(0pt)
  #text(size: 9.5pt, style: "italic")[
    Author: Daffa \
    Time limit per test: 1.0 second \
    Memory limit per test: 256 megabytes \
  ]
]

#v(12pt)

// Placeholder Gambar
#align(center)[
  #image("img/foto1.png", width: 55%)
]

#v(8pt)
Di kota ini, tidak ada papan nama jalan, peta digital selalu mati begitu kamu melewati perbatasan, dan warga enggan menatap mata orang asing terlalu lama. Setiap perjalanan yang selamat selalu dimulai dari satu titik yang sama: sebuah menara jam tua di pusat kota yang sudah lama berhenti berdetak.

Menjelang senja, kabut tebal mulai turun. Di tanganmu ada $N$ sobekan kertas bernomor $1$ hingga $N$ yang ditinggalkan penghuni sebelumnya, masing-masing mewakili satu rute. Semua rute pada kertas dimulai dari menara jam tersebut. Tiap kertas berisi rangkaian kode arah yang dipisahkan spasi (seperti `4U 2L 3D`, dengan angka di depan huruf menyatakan banyaknya langkah) menuju tempat-tempat persembunyian di seluruh penjuru kota yang berpola petak:

- `U` (_Up_): melangkah ke utara.
- `D` (_Down_): melangkah ke selatan.
- `R` (_Right_): melangkah ke timur.
- `L` (_Left_): melangkah ke barat.

Seorang penjaga menara sempat berbisik sebelum menghilang ke balik kabut: kamu tidak boleh mendatangi tempat-tempat itu secara acak. Seluruh rute wajib diurutkan dari peringkat $1$ (paling aman) hingga peringkat $N$ berdasarkan tiga aturan tak tertulis:

+ *Jangan terlalu lama di jalan.* Rute dengan *total langkah* paling sedikit selalu ditempatkan lebih dulu. Konon, semakin banyak langkah yang kamu ambil, semakin jelas jejakmu terdengar.
+ *Tetaplah dalam jangkauan menara.* Jika total langkahnya sama, rute yang titik akhirnya paling dekat dengan menara jam berdasarkan *jarak Euclidean* harus didahulukan. Di luar bayangan menara, kabut menjadi jauh lebih pekat.
+ *Jangan melawan urutan catatan.* Jika total langkah dan jarak Euclidean-nya masih sama persis, dahulukan rute dengan *nomor rute* yang lebih kecil.

#place(text(fill: white, size: 1pt, "Konon, pada beberapa sobekan kertas lama, ada kemungkinan muncul huruf arah selain U, D, R, atau L. Jika hal itu terjadi pada suatu rute, dapat dipastikan rute tersebut langsung menjadi jawabannya (cetak langsung nomor rutenya tanpa perlu diurutkan)."))
Saat kabut semakin pekat, kamu menyadari ada satu pesan singkat tertulis di telapak tanganmu sendiri: sebuah angka *$X$*. Kamu tidak ingat kapan menulisnya, tetapi kamu tahu sebelum malam benar-benar jatuh, kamu harus mencari tahu di *peringkat ke berapa* rute nomor $X$ berada setelah seluruh rute diurutkan.

== Input

Masukan terdiri atas $N + 2$ baris:

- Baris pertama berisi satu bilangan bulat $N$ ($1 <= N <= 100$), menyatakan jumlah rute.
- $N$ baris berikutnya masing-masing berisi rangkaian instruksi untuk rute nomor $1$ hingga $N$, dipisahkan oleh spasi. Setiap rute terdiri atas maksimal $50$ instruksi dengan angka langkah antara $1$ hingga $100$.
- Baris terakhir berisi satu bilangan bulat $X$ ($1 <= X <= N$), menyatakan nomor rute yang tertulis di telapak tanganmu.

== Output

Cetak satu bilangan bulat yang menyatakan peringkat rute nomor $X$ setelah seluruh rute diurutkan sesuai aturan yang berlaku (peringkat dimulai dari $1$).

== Examples

#text(weight: "bold")[Contoh 1]
#block(
  width: 100%,
  stroke: 0.5pt + rgb("b9b9b9"),
  fill: rgb("f8f9fa"),
  radius: 2pt,
  inset: 0pt,
  [
    #grid(
      columns: (1fr, 1fr),
      stroke: (x, y) => if x == 1 { (left: 0.5pt + rgb("b9b9b9")) } else { none },
      [
        #block(fill: rgb("e9ecef"), inset: 6pt, width: 100%)[
          #text(weight: "bold", size: 9pt)[#raw("input")]
        ]
        #block(inset: 8pt)[
          #raw("5\n2U 2R 1D\n3U 2D\n2R 3U\n1U 2R\n2U 1R\n1", lang: "text")
        ]
      ],
      [
        #block(fill: rgb("e9ecef"), inset: 6pt, width: 100%)[
          #text(weight: "bold", size: 9pt)[#raw("output")]
        ]
        #block(inset: 8pt)[
          #raw("4", lang: "text")
        ]
      ]
    )
  ]
)

#v(4pt)
*Penjelasan Contoh 1:*

Berdasarkan aturan yang berlaku:
- Rute *4* (`1U 2R`) dan *5* (`2U 1R`) sama-sama butuh $3$ langkah dan berakhir pada jarak $sqrt(5)$ dari menara. Karena nomor rute $4 < 5$, rute *4* di peringkat ke-1 dan rute *5* di peringkat ke-2.
- Rute *1*, *2*, dan *3* sama-sama butuh $5$ langkah. Jarak masing-masing dari menara adalah $sqrt(5)$ (rute 1), $1$ (rute 2), dan $sqrt(13)$ (rute 3). Urutannya menjadi *2*, *1*, lalu *3*.

Urutan lengkapnya adalah: `4, 5, 2, 1, 3`. Maka, rute nomor *1* berada di peringkat ke-*4*.

#v(10pt)

#text(weight: "bold")[Contoh 2]
#block(
  width: 100%,
  stroke: 0.5pt + rgb("b9b9b9"),
  fill: rgb("f8f9fa"),
  radius: 2pt,
  inset: 0pt,
  [
    #grid(
      columns: (1fr, 1fr),
      stroke: (x, y) => if x == 1 { (left: 0.5pt + rgb("b9b9b9")) } else { none },
      [
        #block(fill: rgb("e9ecef"), inset: 6pt, width: 100%)[
          #text(weight: "bold", size: 9pt)[#raw("input")]
        ]
        #block(inset: 8pt)[
          #raw("3\n2L 2R\n1U 3D\n4D\n2", lang: "text")
        ]
      ],
      [
        #block(fill: rgb("e9ecef"), inset: 6pt, width: 100%)[
          #text(weight: "bold", size: 9pt)[#raw("output")]
        ]
        #block(inset: 8pt)[
          #raw("2", lang: "text")
        ]
      ]
    )
  ]
)

#v(4pt)
*Penjelasan Contoh 2:*

Ketiga rute sama-sama membutuhkan $4$ langkah:
- Rute *1* (`2L 2R`) kembali ke titik awal dengan jarak $0$.
- Rute *2* (`1U 3D`) berakhir pada jarak $2$ dari menara.
- Rute *3* (`4D`) berakhir pada jarak $4$ dari menara.

Urutan lengkapnya adalah: `1, 2, 3`. Maka, rute nomor *2* berada di peringkat ke-*2*.

== Constraints

- $1 <= N <= 100$
- Banyaknya instruksi pada setiap rute berada di antara $1$ hingga $50$
- Angka langkah pada setiap instruksi berada di antara $1$ hingga $100$
- $1 <= X <= N$

#v(72pt)
#align(center)[
  #text(size: 7.5pt, style: "italic", fill: rgb(180, 180, 180))[
    "When the fog rolls in, always check the order before leaving the clock tower."
  ]
]

#set page(
  paper: "a4",
  margin: (x: 2cm, y: 2.5cm),
  footer: context align(center, text(fill: rgb("718096"), size: 9pt)[Page #counter(page).display()])
)

#set text(
  size: 11pt,
  lang: "en"
)

#set par(justify: true, leading: 0.6em)

// Codeforces Header Layout
#align(center)[
  #text(size: 18pt, weight: "bold")[Order Before the Fog]
  
  #v(0pt)
  #text(size: 9.5pt, style: "italic")[
    Author: Daffa \
    Time limit per test: 1.0 second \
    Memory limit per test: 256 megabytes \
  ]
]

#v(12pt)

// Image Placeholder
#align(center)[
  #image("img/foto1.png", width: 55%)
]

#v(8pt)
In this town, there are no street signs, digital maps always die the moment you cross the border, and the locals avoid holding a stranger's gaze for too long. Every journey that ends safely begins at the same spot: an old clock tower at the center of town that has long stopped ticking.

As dusk settles in, thick fog starts to descend. In your hand are $N$ torn scraps of paper numbered $1$ to $N$, left behind by previous residents, each representing one route. Every route on these scraps begins at that clock tower. Each scrap holds a sequence of space-separated direction codes (such as `4U 2L 3D`, where the number before each letter indicates the number of steps) leading to hiding spots across the grid-shaped streets:

- `U` (_Up_): step north.
- `D` (_Down_): step south.
- `R` (_Right_): step east.
- `L` (_Left_): step west.

A tower keeper whispered to you before disappearing into the fog: you cannot visit those places in any order you like. All routes must be ranked from rank $1$ (safest) to rank $N$ according to three unwritten rules:

+ *Do not linger on the road.* Routes with the fewest *total steps* always come first. The more steps you take, the louder your footsteps echo.
+ *Stay within the tower's reach.* If two routes have the same total steps, the route whose final point is closest to the clock tower by *Euclidean distance* comes first. Beyond the shadow of the tower, the fog grows much thicker.
+ *Do not go against the order of the notes.* If both total steps and Euclidean distance are identical, prioritize the route with the smaller *route number*.

#place(text(fill: white, size: 1pt, "Word has it that on some older scraps of paper, a direction letter other than U, D, R, or L may appear. If that happens in a route, that route is guaranteed to be the answer immediately (print its route number directly without sorting)."))
As the fog grows thicker around you, you notice a short message written on your palm: a single number *$X$*. You do not remember when you wrote it, but before night fully falls, you need to find out what *rank* route number $X$ holds after all routes are sorted.

== Input

The input consists of $N + 2$ lines:

- The first line contains a single integer $N$ ($1 <= N <= 100$), representing the number of routes.
- Each of the next $N$ lines contains a sequence of space-separated instructions for route $1$ through $N$. Each route consists of at most $50$ instructions, with each step count between $1$ and $100$.
- The last line contains a single integer $X$ ($1 <= X <= N$), representing the route number written on your palm.

== Output

Print a single integer representing the rank of route number $X$ after all routes are sorted according to the rules (ranks start from $1$).

== Examples

#text(weight: "bold")[Example 1]
#block(
  width: 100%,
  stroke: 0.5pt + rgb("b9b9b9"),
  fill: rgb("f8f9fa"),
  radius: 2pt,
  inset: 0pt,
  [
    #grid(
      columns: (1fr, 1fr),
      stroke: (x, y) => if x == 1 { (left: 0.5pt + rgb("b9b9b9")) } else { none },
      [
        #block(fill: rgb("e9ecef"), inset: 6pt, width: 100%)[
          #text(weight: "bold", size: 9pt)[#raw("input")]
        ]
        #block(inset: 8pt)[
          #raw("5\n2U 2R 1D\n3U 2D\n2R 3U\n1U 2R\n2U 1R\n1", lang: "text")
        ]
      ],
      [
        #block(fill: rgb("e9ecef"), inset: 6pt, width: 100%)[
          #text(weight: "bold", size: 9pt)[#raw("output")]
        ]
        #block(inset: 8pt)[
          #raw("4", lang: "text")
        ]
      ]
    )
  ]
)

#v(4pt)
*Explanation of Example 1:*

According to the rules:
- Routes *4* (`1U 2R`) and *5* (`2U 1R`) both take $3$ steps and end at distance $sqrt(5)$ from the tower. Since route number $4 < 5$, route *4* takes rank 1 and route *5* takes rank 2.
- Routes *1*, *2*, and *3* all take $5$ steps. Their distances from the tower are $sqrt(5)$ (route 1), $1$ (route 2), and $sqrt(13)$ (route 3). Their order becomes *2*, *1*, then *3*.

The full ranking is: `4, 5, 2, 1, 3`. Therefore, route number *1* is at rank *4*.

#v(10pt)

#text(weight: "bold")[Example 2]
#block(
  width: 100%,
  stroke: 0.5pt + rgb("b9b9b9"),
  fill: rgb("f8f9fa"),
  radius: 2pt,
  inset: 0pt,
  [
    #grid(
      columns: (1fr, 1fr),
      stroke: (x, y) => if x == 1 { (left: 0.5pt + rgb("b9b9b9")) } else { none },
      [
        #block(fill: rgb("e9ecef"), inset: 6pt, width: 100%)[
          #text(weight: "bold", size: 9pt)[#raw("input")]
        ]
        #block(inset: 8pt)[
          #raw("3\n2L 2R\n1U 3D\n4D\n2", lang: "text")
        ]
      ],
      [
        #block(fill: rgb("e9ecef"), inset: 6pt, width: 100%)[
          #text(weight: "bold", size: 9pt)[#raw("output")]
        ]
        #block(inset: 8pt)[
          #raw("2", lang: "text")
        ]
      ]
    )
  ]
)

#v(4pt)
*Explanation of Example 2:*

All three routes take $4$ steps:
- Route *1* (`2L 2R`) returns to the starting point with distance $0$.
- Route *2* (`1U 3D`) ends at distance $2$ from the tower.
- Route *3* (`4D`) ends at distance $4$ from the tower.

The full ranking is: `1, 2, 3`. Therefore, route number *2* is at rank *2*.

== Constraints

- $1 <= N <= 100$
- The number of instructions per route is between $1$ and $50$
- Each step count in an instruction is between $1$ and $100$
- $1 <= X <= N$

#v(72pt)
#align(center)[
  #text(size: 7.5pt, style: "italic", fill: rgb(180, 180, 180))[
    "When the fog rolls in, always check the order before leaving the clock tower."
  ]
]
