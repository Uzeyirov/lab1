import sqlite3

# ==== 1. Baza və əlaqə yaradılması ====
db = sqlite3.connect("filmler.db")
cursor = db.cursor()

# ==== 2. Filmlər cədvəlinin yaradılması ====
cursor.execute("""
CREATE TABLE IF NOT EXISTS filmler (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    film_adi TEXT,
    buraxilis_tarixi INTEGER,
    rejissor TEXT,
    janr TEXT,
    muddet INTEGER
)
""")

# ==== 3. 15 film əlavə edilməsi ====
filmler = [
    ("Inception", 2010, "Christopher Nolan", "Elmi-fantastika", 148),
    ("Titanic", 1997, "James Cameron", "Romantik", 195),
    ("The Godfather", 1972, "Francis Ford Coppola", "Dram", 175),
    ("The Dark Knight", 2008, "Christopher Nolan", "Aksiyon", 152),
    ("Pulp Fiction", 1994, "Quentin Tarantino", "Cinayət", 154),
    ("Forrest Gump", 1994, "Robert Zemeckis", "Dram", 142),
    ("Interstellar", 2014, "Christopher Nolan", "Elmi-fantastika", 169),
    ("Gladiator", 2000, "Ridley Scott", "Tarixi", 155),
    ("Home Alone", 1990, "Chris Columbus", "Komediya", 103),
    ("The Matrix", 1999, "Wachowski Brothers", "Elmi-fantastika", 136),
    ("The Shawshank Redemption", 1994, "Frank Darabont", "Dram", 142),
    ("Avatar", 2009, "James Cameron", "Elmi-fantastika", 162),
    ("Joker", 2019, "Todd Phillips", "Dram", 122),
    ("Toy Story", 1995, "John Lasseter", "Animasiya", 81),
    ("The Hangover", 2009, "Todd Phillips", "Komediya", 100)
]

cursor.executemany("""
INSERT INTO filmler (film_adi, buraxilis_tarixi, rejissor, janr, muddet)
VALUES (?, ?, ?, ?, ?)
""", filmler)

db.commit()

# ==== 4. Film adlarını və janrlarını çap edən funksiya ====
def filmlerin_adlari_ve_janrlari():
    cursor.execute("SELECT film_adi, janr FROM filmler")
    for film_adi, janr in cursor.fetchall():
        print(f"{film_adi} — {janr}")

# ==== 5. İstifadəçinin daxil etdiyi ildən sonra buraxılmış filmləri qaytaran funksiya ====
def filmler_ilden_sonra(il):
    cursor.execute("SELECT film_adi, buraxilis_tarixi FROM filmler WHERE buraxilis_tarixi > ?", (il,))
    netice = cursor.fetchall()
    if netice:
        print(f"{il}-dən sonra buraxılmış filmlər:")
        for film_adi, tarix in netice:
            print(f"{film_adi} ({tarix})")
    else:
        print("Bu ildən sonra film tapılmadı.")

# ==== 6. Verilmiş id-li filmin rejissorunu dəyişmək ====
def rejissor_deyis(id, yeni_rejissor):
    cursor.execute("UPDATE filmler SET rejissor = ? WHERE id = ?", (yeni_rejissor, id))
    db.commit()
    print(f"ID {id}-li filmin rejissoru dəyişdirildi: {yeni_rejissor}")

# ==== 7. id=9 olan filmin janrını 'Komediya' olaraq dəyişmək ====
cursor.execute("UPDATE filmler SET janr = 'Komediya' WHERE id = 9")
db.commit()

# ==== 8. Müddəti 120 dəqiqədən çox olan Komediya filmlərini silmək ====
cursor.execute("DELETE FROM filmler WHERE janr = 'Komediya' AND muddet > 120")
db.commit()

# ==== Test üçün funksiyaların çağırılması ====
print("🎬 Bütün film adları və janrları:")
filmlerin_adlari_ve_janrlari()

print("\n📅 2000-dən sonra buraxılan filmlər:")
filmler_ilden_sonra(2000)

rejissor_deyis(5, "Rejissor 23")

print("\n🗑️ 5) 120 dəqiqədən uzun Komediya filmləri silindi (artıq icra olunub).")

# ==== Bağlantının bağlanması ====
db.close()