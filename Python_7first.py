import sqlite3

connection = sqlite3.connect("Cerinta7_PRIMA_metoda.db")
cursor = connection.cursor()


cursor.execute("CREATE TABLE IF NOT EXISTS Grupe (nr_grupa INTEGER PRIMARY KEY NOT NULL, an VARCHAR(3), nr_studenti INTEGER)")
cursor.execute("CREATE TABLE IF NOT EXISTS Materii (nume_materie VARCHAR(50) PRIMARY KEY, cod_materie INTEGER, nr_grupa VARCHAR(50) NOT NULL, nr_credite INTEGER, nivel VARCHAR(20), sistem_scriere VARCHAR(50),FOREIGN KEY (nr_grupa) REFERENCES Grupe(nr_grupa))")
cursor.execute("CREATE TABLE IF NOT EXISTS Sali (nume_materie VARCHAR(50), cladire VARCHAR(10), sala INTEGER, etaj VARCHAR(3),FOREIGN KEY (nume_materie) REFERENCES Materii(nume_materie))")
cursor.execute("CREATE TABLE IF NOT EXISTS Profesori (nume_materie VARCHAR(50), ID_profesor INTEGER, nume_profesor VARCHAR(50), FOREIGN KEY (nume_materie) REFERENCES Materii(nume_materie))")


cursor.execute("INSERT INTO Grupe VALUES (11, 'I', 30)")
cursor.execute("INSERT INTO Grupe VALUES (12, 'I', 28)")
cursor.execute("INSERT INTO Grupe VALUES (13, 'I', 27)")
cursor.execute("INSERT INTO Grupe VALUES (21, 'II', 31)")
cursor.execute("INSERT INTO Grupe VALUES (22, 'II', 29)")
cursor.execute("INSERT INTO Grupe VALUES (23, 'II', 34)")
cursor.execute("INSERT INTO Grupe VALUES (31, 'III', 29)")
cursor.execute("INSERT INTO Grupe VALUES (32, 'III', 39)")
cursor.execute("INSERT INTO Grupe VALUES (33, 'III', 15)")
cursor.execute("INSERT INTO Grupe VALUES (34, 'III', 17)")
cursor.execute("INSERT INTO Grupe VALUES (35, 'III', 19)")


cursor.execute("INSERT INTO Materii VALUES ('Română', 88, '11', 4, 'avansat', 'alfabet latin')")
cursor.execute("INSERT INTO Materii VALUES ('Engleză', 212, '12', 5, 'avansat', 'alfabet latin')")
cursor.execute("INSERT INTO Materii VALUES ('Spaniolă', 343, '13', 3, 'avansat', 'alfabet latin')")
cursor.execute("INSERT INTO Materii VALUES ('Italiană', 484, '21', 2, 'intermediar', 'alfabet latin')")
cursor.execute("INSERT INTO Materii VALUES ('Franceză', 557, '22', 2, 'avansat', 'alfabet latin')")
cursor.execute("INSERT INTO Materii VALUES ('Germană', 606, '23', 2, 'începător', 'alfabet latin')")
cursor.execute("INSERT INTO Materii VALUES ('Japoneză', 757, '31', 3, 'intermediar', 'kanji+kana')")
cursor.execute("INSERT INTO Materii VALUES ('Coreeană', 818, '32', 3, 'intermediar', 'hangul')")
cursor.execute("INSERT INTO Materii VALUES ('Chineză', 9569, '33', 4, 'intermediar', 'hanzi')")
cursor.execute("INSERT INTO Materii VALUES ('Norvegiană', 110, '34', 2, 'începător', 'alfabet latin')")
cursor.execute("INSERT INTO Materii VALUES ('Arabă', 161, '35', 2, 'începător', 'abjad')")


cursor.execute("INSERT INTO Sali VALUES ('Română', 'R', 101, 'I')")
cursor.execute("INSERT INTO Sali VALUES ('Engleză', 'E', 202, 'I')")
cursor.execute("INSERT INTO Sali VALUES ('Spaniolă', 'S', 303, 'II')")
cursor.execute("INSERT INTO Sali VALUES ('Italiană', 'I', 404, 'I')")
cursor.execute("INSERT INTO Sali VALUES ('Franceză', 'F', 505, 'II')")
cursor.execute("INSERT INTO Sali VALUES ('Germană', 'G', 606, 'III')")
cursor.execute("INSERT INTO Sali VALUES ('Japoneză', 'J', 707, 'III')")
cursor.execute("INSERT INTO Sali VALUES ('Coreeană', 'C', 808, 'III')")
cursor.execute("INSERT INTO Sali VALUES ('Chineză', 'H', 909, 'II')")
cursor.execute("INSERT INTO Sali VALUES ('Norvegiană', 'N', 818, 'I')")
cursor.execute("INSERT INTO Sali VALUES ('Arabă', 'A', 828, 'II')")


cursor.execute("INSERT INTO Profesori VALUES ('Română', 6605, 'Delkea Adriana')")
cursor.execute("INSERT INTO Profesori VALUES ('Engleză', 1111, 'Costache Carla')")
cursor.execute("INSERT INTO Profesori VALUES ('Spaniolă', 2511, 'Popescu Maria')")
cursor.execute("INSERT INTO Profesori VALUES ('Italiană', 3011, 'Mușat Andreea')")
cursor.execute("INSERT INTO Profesori VALUES ('Franceză', 2911, 'Petre Ionela')")
cursor.execute("INSERT INTO Profesori VALUES ('Germană', 2203, 'Tefeleu Andreea')")
cursor.execute("INSERT INTO Profesori VALUES ('Japoneză', 1901, 'Stănișor Simona')")
cursor.execute("INSERT INTO Profesori VALUES ('Coreeană', 2707, 'Petrăreanu Raluca')")
cursor.execute("INSERT INTO Profesori VALUES ('Chineză', 2212, 'Bulai Adina')")
cursor.execute("INSERT INTO Profesori VALUES ('Norvegiană', 1510, 'Dumitrescu Andreea')")
cursor.execute("INSERT INTO Profesori VALUES ('Arabă', 2406, 'Warwar Miryam')")



connection.commit()

import sqlite3

class ActualizareBazaDate:
    def __init__(self, db_name):
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()

    def actualizare_nume_materie(self, nume_vechi, nume_nou):
       
        self.cursor.execute("UPDATE Materii SET nume_materie = ? WHERE nume_materie = ?", (nume_nou, nume_vechi))
        self.connection.commit()

    def __del__(self):
        self.connection.close()


def trigger_actualizare_materie(nume_vechi, nume_nou):
    connection = sqlite3.connect("Cerinta7_PRIMA_metoda.db")
    cursor = connection.cursor()

   
    cursor.execute("UPDATE Sali SET nume_materie = ? WHERE nume_materie = ?", (nume_nou, nume_vechi))
    cursor.execute("UPDATE Profesori SET nume_materie = ? WHERE nume_materie = ?", (nume_nou, nume_vechi))

    connection.commit()
    connection.close()


actualizare_bd = ActualizareBazaDate("Cerinta7_PRIMA_metoda.db")
actualizare_bd.actualizare_nume_materie("Chineză", "Limba Chineză")
trigger_actualizare_materie("Chineză", "Limba Chineză")
connection.commit()



