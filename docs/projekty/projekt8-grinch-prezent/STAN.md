# Projekt 8 – reel „The PERFECT baby GIFT doesn't exi-” (konkurencja)

## Klatki (2026-12-02)
- Film 13,6 s, 720×1280, 30 kl./s. 20 klatek w `klatki/` (+ `contact_sheet.jpg`, `frames.json`). Zamiana: zdublowana czarna klatka 12,8 s → upadek z jeździka 7,75 s.
- Tekst na ekranie przez cały film: „The PERFECT baby GIFT doesn't exi-” + emoji (u góry). Koniec 11,75–13,6 s: czarny ekran z tym napisem.
- Dźwięk: piosenka z wokalem (muzyka podkładowa), brak lektora.
- Struktura: 0–2,7 s dom – tata „wypuszcza” dziecko w kostiumie zielonego stworka w stroju Mikołaja, ujęcie z kanapy (nogi w kratę na pierwszym planie), dziecko ląduje na nogach osoby nagrywającej; 3,0–6,3 s sklep/galeria – dziecko idzie samo po błyszczącej posadzce; 6,5–8,8 s jedzie na żółtym jeździku, przewraca się (7,75), wstaje przy jeździku; 9,0–10,0 s dom – stoi przy komodzie, widok z tyłu (rogi na kapturze); 10,3–11,6 s raczkuje po dywanie; 11,75–13,6 s czarny ekran z napisem.

## 50 klatek (2026-12-02, nowa stała zasada użytkownika: 50 zamiast 20)
- `klatki50/` – 50 klatek co ok. 0,2–0,4 s (+ arkusz, frames.json). Upadek z jeździka złapany (7,59 i 7,80 s). Końcówka 11,95–13,58 s to 8 prawie identycznych czarnych klatek z napisem (zostawione, żeby było równo 50).
- Skill video-frame-extractor: domyślnie `--count 50`.

## Skrócona wersja (2026-12-05)
- Użytkownik: film będzie tylko do 8,9 s (nowy plik = pierwsze 8,9 s tego samego reela: dom → galeria → jeździk, kończy się, gdy dziecko stoi przy jeździku).
- Z `klatki50/` usunięte klatki 33–50 (9,09–13,58 s: komoda, raczkowanie, czarna plansza). Zostaje 32 klatki (0,00–8,87 s), numeracja bez zmian. Nowy arkusz i frames.json.
