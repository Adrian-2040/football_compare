# Przypadki testowe dla testera manualnego

Aplikacja: Porównywarka statystyk piłkarzy
Adres: http://127.0.0.1:5000 (uruchomienie: `python run.py`)

---

**ID:** TC001
**Tytuł:** Wyświetlenie strony głównej
**Warunki początkowe:** Aplikacja jest uruchomiona.
**Kroki testowe:**
1. Otwórz w przeglądarce adres http://127.0.0.1:5000.
**Oczekiwany rezultat:** Widoczny nagłówek "Porównywarka statystyk piłkarzy", dwie listy wyboru i przycisk "Porównaj". Tabeli nie ma.

---

**ID:** TC002
**Tytuł:** Lista zawiera 30 piłkarzy
**Warunki początkowe:** Aplikacja jest uruchomiona, strona główna otwarta.
**Kroki testowe:**
1. Kliknij pierwszą listę "pierwszy piłkarz".
2. Policz pozycje na liście.
**Oczekiwany rezultat:** Lista zawiera 30 piłkarzy posortowanych alfabetycznie (pierwszy: Achraf Hakimi).

---

**ID:** TC003
**Tytuł:** Porównanie dwóch różnych piłkarzy
**Warunki początkowe:** Strona główna otwarta.
**Kroki testowe:**
1. W pierwszej liście wybierz "Robert Lewandowski".
2. W drugiej liście wybierz "Lionel Messi".
3. Kliknij "Porównaj".
**Oczekiwany rezultat:** Tabela pokazuje różnice: występy 5, gole 10, asysty -12.

---

**ID:** TC004
**Tytuł:** Zdanie podsumowujące pod tabelą
**Warunki początkowe:** Wykonano TC003.
**Kroki testowe:**
1. Przeczytaj tekst pod tabelą.
**Oczekiwany rezultat:** Wyświetla się zdanie "W statystyce przeważa: Robert Lewandowski".

---

**ID:** TC005
**Tytuł:** Wybór tego samego piłkarza
**Warunki początkowe:** Strona główna otwarta.
**Kroki testowe:**
1. W obu listach wybierz "Rodri".
2. Kliknij "Porównaj".
**Oczekiwany rezultat:** Czerwony komunikat "Wybierz dwóch różnych piłkarzy". Tabeli nie ma.

---

**ID:** TC006
**Tytuł:** Brak wyboru piłkarzy
**Warunki początkowe:** Strona główna otwarta.
**Kroki testowe:**
1. Nie wybieraj żadnego piłkarza.
2. Kliknij "Porównaj".
**Oczekiwany rezultat:** Czerwony komunikat "Wybierz obu piłkarzy".

---

**ID:** TC007
**Tytuł:** Wybrany tylko jeden piłkarz
**Warunki początkowe:** Strona główna otwarta.
**Kroki testowe:**
1. W pierwszej liście wybierz "Harry Kane".
2. Drugą listę zostaw pustą.
3. Kliknij "Porównaj".
**Oczekiwany rezultat:** Czerwony komunikat "Wybierz obu piłkarzy".

---

**ID:** TC008
**Tytuł:** Zachowanie wyboru po porównaniu
**Warunki początkowe:** Strona główna otwarta.
**Kroki testowe:**
1. Wybierz "Kylian Mbappe" i "Erling Haaland".
2. Kliknij "Porównaj".
**Oczekiwany rezultat:** Po przeładowaniu strony na obu listach nadal są zaznaczeni ci sami piłkarze.

---

**ID:** TC009
**Tytuł:** API zwraca listę piłkarzy
**Warunki początkowe:** Aplikacja jest uruchomiona.
**Kroki testowe:**
1. Otwórz http://127.0.0.1:5000/api/players.
**Oczekiwany rezultat:** Przeglądarka pokazuje dane JSON z 30 piłkarzami.

---

**ID:** TC010
**Tytuł:** API zwraca błąd 404 dla nieistniejącego piłkarza
**Warunki początkowe:** Aplikacja jest uruchomiona.
**Kroki testowe:**
1. Otwórz http://127.0.0.1:5000/api/compare?first_id=1&second_id=999.
**Oczekiwany rezultat:** Odpowiedź JSON z polem "error" zawierającym "999" (kod HTTP 404).

---

**ID:** TC011
**Tytuł:** API zwraca błąd 400 dla tego samego piłkarza
**Warunki początkowe:** Aplikacja jest uruchomiona.
**Kroki testowe:**
1. Otwórz http://127.0.0.1:5000/api/compare?first_id=1&second_id=1.
**Oczekiwany rezultat:** Odpowiedź JSON z błędem "Wybierz dwóch różnych piłkarzy" (kod HTTP 400).