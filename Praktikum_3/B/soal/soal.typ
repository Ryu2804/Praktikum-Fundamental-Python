// ============================================================
// Soal Competitive Programming
// Judul: Pohon Ekspresi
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

#let judul-soal = "B - Pohon Ekspresi"
#let batas-waktu = "500ms"
#let batas-memori = "256 MB"
#let sumber-soal = "Orisinal"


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
    Author: rust devil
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

Kompilator dan kalkulator tidak membaca ekspresi seperti manusia. Mereka
mengubah ekspresi menjadi sebuah *pohon*, yaitu struktur yang menunjukkan
operasi mana yang dikerjakan lebih dulu dan apa saja operannya.

Misalkan ekspresi `5 + (3 * 2)`. Operasi `3 * 2` dikerjakan lebih dulu,
lalu hasilnya dijumlahkan dengan $5$. Pohon dari ekspresi ini dapat
dituliskan dalam bentuk _prefix_ dengan tanda kurung, yaitu operator
ditulis lebih dulu, diikuti operan kiri dan operan kanan:

#align(center)[`(+ 5 (* 3 2))`]

Kamu diberikan sebuah ekspresi yang *setiap operasinya sudah dibungkus
tanda kurung*, sehingga tidak ada urutan prioritas yang perlu kamu
pikirkan. Ubahlah ekspresi tersebut ke bentuk pohon di atas.

Secara formal, sebuah ekspresi adalah salah satu dari:

- sebuah bilangan bulat, atau
- `( A op B )`, dengan `A` dan `B` adalah ekspresi dan `op` adalah salah
  satu dari `+`, `-`, atau `*`.

Pohon dari sebuah bilangan adalah bilangan itu sendiri. Pohon dari
`( A op B )` adalah `(op X Y)`, dengan `X` dan `Y` berturut-turut adalah
pohon dari `A` dan `B`.


// ============================================================
// Input
// ============================================================

#judul-bagian[Input]

Satu baris berisi sebuah ekspresi. Setiap token (bilangan, operator,
`(`, dan `)`) dipisahkan oleh tepat satu spasi.


// ============================================================
// Output
// ============================================================

#judul-bagian[Output]

Cetak pohon dari ekspresi tersebut. Pada keluaran, tidak ada spasi
setelah `(` dan tidak ada spasi sebelum `)`. Operator, operan kiri, dan
operan kanan dipisahkan oleh tepat satu spasi.


// ============================================================
// Batasan
// ============================================================

#judul-bagian[Batasan]

- Banyaknya operator pada ekspresi tidak lebih dari $200$.
- Setiap bilangan bulat berada pada rentang $0$ sampai $1000$.
- Ekspresi dijamin valid dan mengikuti bentuk pada deskripsi soal.


// ============================================================
// Contoh 1
// ============================================================

#judul-bagian[Contoh 1]

#contoh(
  "5",
  "5",
)

#judul-bagian[Penjelasan Contoh 1]

Ekspresi hanya berupa satu bilangan, sehingga pohonnya adalah bilangan itu
sendiri.


// ============================================================
// Contoh 2
// ============================================================

#judul-bagian[Contoh 2]

#contoh(
  "( 5 + ( 3 * 2 ) )",
  "(+ 5 (* 3 2))",
)

#judul-bagian[Penjelasan Contoh 2]

Operasi terdalam adalah `( 3 * 2 )` yang menjadi `(* 3 2)`. Operasi
terluar adalah penjumlahan antara $5$ dan hasil tersebut, sehingga
menjadi `(+ 5 (* 3 2))`.


// ============================================================
// Contoh 3
// ============================================================

#judul-bagian[Contoh 3]

#contoh(
  "( ( 10 - 4 ) - ( 7 + ( 2 * 3 ) ) )",
  "(- (- 10 4) (+ 7 (* 2 3)))",
)

#judul-bagian[Penjelasan Contoh 3]

Operan kiri dari pengurangan terluar adalah `( 10 - 4 )` dan operan
kanannya adalah `( 7 + ( 2 * 3 ) )`. Urutan operan kiri dan kanan harus
dipertahankan.



// ============================================================
// English Translation
// ============================================================

#pagebreak()
#set text(lang: "en")

#align(center)[
  #text(
    size: 20pt,
    weight: "bold",
    "B - Expression Tree",
  )

  #v(0.55em)

  #text(size: 10pt)[
    Author: rust devil
  ]

  #text(size: 10pt)[
    Time Limit: #batas-waktu
  ]

  #text(size: 10pt)[
    Memory Limit: #batas-memori
  ]

]

#judul-bagian[Problem Description]

So here's the thing: compilers and calculators don't read math the way
we do. They turn an expression into a *tree*, basically a structure that
tells you which operation goes first and what its operands are.

Take `5 + (3 * 2)`. You do `3 * 2` first, then add $5$ to whatever you
got. The tree for this one can be written in _prefix_ form with
parentheses: the operator goes first, then the left operand, then the
right operand:

#align(center)[`(+ 5 (* 3 2))`]

You're given an expression where *every single operation is already
wrapped in parentheses*, so no need to stress about operator precedence
at all. Your job is just to turn it into the tree form above.

Formally, an expression is one of these:

- an integer, or
- `( A op B )`, where `A` and `B` are expressions and `op` is one of
  `+`, `-`, or `*`.

The tree of a number is just the number itself. The tree of
`( A op B )` is `(op X Y)`, where `X` and `Y` are the trees of `A` and
`B`, in that order.

#judul-bagian[Input]

One line with an expression. Every token (numbers, operators, `(`, and
`)`) is separated by exactly one space.

#judul-bagian[Output]

Print the tree of the expression. In the output, there's no space right
after `(` and no space right before `)`. The operator, left operand, and
right operand are separated by exactly one space.

#judul-bagian[Constraints]

- The expression has at most $200$ operators.
- Every integer is between $0$ and $1000$.
- The expression is guaranteed to be valid and follow the format in the
  description.

#judul-bagian[Example 1]

#contoh(
  "5",
  "5",
)

#judul-bagian[Explanation of Example 1]

It's literally just one number, so the tree is the number itself. Easy.

#judul-bagian[Example 2]

#contoh(
  "( 5 + ( 3 * 2 ) )",
  "(+ 5 (* 3 2))",
)

#judul-bagian[Explanation of Example 2]

The innermost operation is `( 3 * 2 )`, which turns into `(* 3 2)`. The
outermost one adds $5$ to that, so you end up with `(+ 5 (* 3 2))`.

#judul-bagian[Example 3]

#contoh(
  "( ( 10 - 4 ) - ( 7 + ( 2 * 3 ) ) )",
  "(- (- 10 4) (+ 7 (* 2 3)))",
)

#judul-bagian[Explanation of Example 3]

The left operand of the outer subtraction is `( 10 - 4 )` and the right
one is `( 7 + ( 2 * 3 ) )`. Don't swap them, the left and right order
has to stay exactly the same.
