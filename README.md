# Proyek Akhir Teknik Kompilasi

## Representasi Tahapan Kompilasi Menggunakan Konstruksi While

### Identitas Mahasiswa

- **Nama:** Anandriyan Aditya Zaky
- **NIM:** 231011401777
- **Kelas:** 06TPLM002

---

## Deskripsi Proyek

Proyek ini merupakan implementasi sederhana dari tahapan proses kompilasi menggunakan bahasa pemrograman Python. Konstruksi sintaksis yang dipilih adalah perulangan **while**. Program ini mensimulasikan proses kompilasi mulai dari analisis leksikal, analisis sintaksis, analisis semantik, hingga menghasilkan **Three-Address Code (TAC)**.

---

## Pattern (Grammar BNF)

Grammar yang digunakan untuk merepresentasikan konstruksi perulangan **while** adalah sebagai berikut:

```bnf
<while_stmt> ::= "while" "(" <condition> ")" "{" <statement> "}"

<condition> ::= <identifier> <operator> <number>

<statement> ::= <identifier> "=" <identifier> "+" <number> ";"

<identifier> ::= letter (letter | digit)*

<operator> ::= "<" | ">" | "<=" | ">=" | "=="

<number> ::= digit+
```

---

## Analisis Leksikal (Lexical Analysis)

Analisis leksikal merupakan tahap pertama dalam proses kompilasi. Pada tahap ini, source code dipecah menjadi sekumpulan token yang nantinya akan digunakan pada proses analisis sintaksis.

Pada program ini, proses analisis leksikal dilakukan menggunakan **Regular Expression (Regex)** pada fungsi `lexical_analysis()`. Fungsi tersebut membaca source code kemudian mengidentifikasi setiap komponen bahasa pemrograman seperti keyword, identifier, operator, angka, tanda kurung, kurung kurawal, dan tanda titik koma.

### Source Code

```c
while (x < 10) {
    x = x + 1;
}
```

### Hasil Tokenisasi

| Token | Jenis Token |
|--------|-------------|
| while | KEYWORD |
| ( | LPAREN |
| x | IDENTIFIER |
| < | OPERATOR |
| 10 | NUMBER |
| ) | RPAREN |
| { | LBRACE |
| x | IDENTIFIER |
| = | ASSIGN |
| x | IDENTIFIER |
| + | PLUS |
| 1 | NUMBER |
| ; | SEMICOLON |
| } | RBRACE |

Berdasarkan hasil tokenisasi tersebut, program berhasil memecah source code menjadi token-token yang akan digunakan pada tahap analisis sintaksis.

---

## Analisis Sintaksis (Syntax Analysis)

Analisis sintaksis merupakan tahap kedua dalam proses kompilasi. Pada tahap ini, token-token yang dihasilkan dari analisis leksikal diperiksa apakah telah sesuai dengan aturan tata bahasa (grammar) yang telah ditentukan.

Pada program ini, analisis sintaksis dilakukan oleh fungsi `syntax_analysis()`. Fungsi tersebut memeriksa apakah program diawali dengan keyword `while`. Jika struktur tidak sesuai, program akan menghasilkan pesan kesalahan (*Syntax Error*). Apabila struktur sesuai, fungsi akan membentuk sebuah **Abstract Syntax Tree (AST)** sederhana.

### Hasil Abstract Syntax Tree (AST)

```text
{
    'type': 'While',
    'condition': {
        'left': 'x',
        'operator': '<',
        'right': '10'
    },
    'body': {
        'target': 'x',
        'left': 'x',
        'operator': '+',
        'right': '1'
    }
}
```

### Penjelasan AST

AST yang terbentuk memiliki dua bagian utama, yaitu:

- **Condition**, yang berisi kondisi perulangan `x < 10`.
- **Body**, yang berisi operasi di dalam perulangan yaitu `x = x + 1`.

Dengan adanya AST, struktur program tidak lagi dipandang sebagai kumpulan karakter atau token, melainkan sebagai struktur data yang lebih mudah diproses pada tahap analisis semantik dan generasi kode.

---

## Analisis Semantik (Semantic Analysis)

Analisis semantik merupakan tahap ketiga dalam proses kompilasi. Setelah struktur program dinyatakan benar pada tahap sintaksis, tahap ini bertujuan untuk memastikan bahwa program memiliki makna yang valid sesuai aturan semantik.

Pada program ini, analisis semantik dilakukan oleh fungsi `semantic_analysis()`. Fungsi tersebut memeriksa apakah variabel yang digunakan pada kondisi perulangan sama dengan variabel yang diperbarui di dalam badan perulangan.

Sebagai contoh:

```c
while (x < 10) {
    x = x + 1;
}
```

Variabel yang digunakan pada kondisi adalah `x`, sedangkan variabel yang diperbarui di dalam perulangan juga `x`. Oleh karena itu, program menyatakan bahwa analisis semantik berhasil.

### Hasil Analisis Semantik

```text
Semantik Valid
```

Apabila variabel yang digunakan pada kondisi berbeda dengan variabel yang diperbarui, maka program akan menghasilkan pesan kesalahan (*Semantic Error*). Hal ini menunjukkan bahwa analisis semantik berfungsi untuk melakukan validasi sederhana terhadap konsistensi penggunaan variabel.

---

## Generasi Three-Address Code (TAC)

Tahap terakhir pada simulasi kompilasi ini adalah menghasilkan **Three-Address Code (TAC)**. TAC merupakan representasi kode antara (*Intermediate Code*) yang digunakan oleh compiler sebelum menghasilkan kode mesin.

Pada program ini, proses pembuatan TAC dilakukan oleh fungsi `generate_tac()`. Fungsi tersebut mengambil informasi dari AST kemudian mengubahnya menjadi instruksi-instruksi sederhana yang mudah diproses.

### Hasil Three-Address Code (TAC)

```text
L1:
ifFalse x < 10 goto L2
t1 = x + 1
x = t1
goto L1
L2:
```

### Penjelasan Three-Address Code

- `L1:` merupakan label awal perulangan.
- `ifFalse x < 10 goto L2` memeriksa kondisi perulangan. Jika kondisi bernilai salah, program berpindah ke label `L2`.
- `t1 = x + 1` melakukan operasi penjumlahan dan menyimpan hasilnya ke variabel sementara (`t1`).
- `x = t1` menyalin nilai dari variabel sementara ke variabel `x`.
- `goto L1` mengembalikan alur program ke awal perulangan.
- `L2:` merupakan label akhir yang menandakan proses perulangan selesai.

---

## Kesimpulan

Program yang dibuat telah berhasil mensimulasikan tahapan utama dalam proses kompilasi menggunakan konstruksi perulangan `while`. Tahapan yang berhasil direpresentasikan meliputi analisis leksikal, analisis sintaksis, analisis semantik, serta generasi Three-Address Code (TAC).

Melalui simulasi ini dapat dipahami bahwa setiap tahapan kompilasi memiliki fungsi yang berbeda. Analisis leksikal bertugas memecah source code menjadi token, analisis sintaksis membentuk struktur program dalam bentuk Abstract Syntax Tree (AST), analisis semantik melakukan validasi sederhana terhadap konsistensi variabel, sedangkan tahap generasi kode menghasilkan representasi kode antara berupa Three-Address Code (TAC).

Meskipun program ini merupakan simulasi sederhana, implementasi yang dibuat telah menggambarkan alur dasar proses kerja sebuah compiler sesuai dengan tujuan pembelajaran pada mata kuliah Teknik Kompilasi.

---

## Output Program

```text
===== SOURCE CODE =====

while (x < 10) {
    x = x + 1;
}

===== HASIL ANALISIS LEKSIKAL =====
while      -> KEYWORD
(          -> LPAREN
x          -> IDENTIFIER
<          -> OPERATOR
10         -> NUMBER
)          -> RPAREN
{          -> LBRACE
x          -> IDENTIFIER
=          -> ASSIGN
x          -> IDENTIFIER
+          -> PLUS
1          -> NUMBER
;          -> SEMICOLON
}          -> RBRACE

===== ANALISIS SINTAKSIS (AST) =====
{'type': 'While', 'condition': {'left': 'x', 'operator': '<', 'right': '10'}, 'body': {'target': 'x', 'left': 'x', 'operator': '+', 'right': '1'}}

===== ANALISIS SEMANTIK =====
Semantik Valid

===== THREE ADDRESS CODE =====
L1:
ifFalse x < 10 goto L2
t1 = x + 1
x = t1
goto L1
L2:
```