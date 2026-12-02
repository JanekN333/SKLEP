# Stałe zasady użytkownika

- **KOSZTY – ZAWSZE PYTAJ (najważniejsze):** przed KAŻDYM płatnym generowaniem (obrazy, wideo, motion control, upscale, audio – każdy model, każde narzędzie, także ponowienie i model zapasowy) sprawdź cenę (`estimate_video_cost` / `estimate_image_cost`, a gdy narzędzie nie wycenia – napisz, że cena nieznana), podaj ją użytkownikowi i CZEKAJ na wyraźne „tak”. „Rób”, „dawaj”, wybór klatki to NIE zgoda na koszt. Bez wyjątków.
- **Powiadomienia na telefon (zawsze):** po zakończeniu każdego zadania i przy każdym pytaniu do użytkownika wyślij powiadomienie narzędziem `PushNotification` (krótko, po polsku, max 200 znaków: co jest gotowe albo o co pytasz).
- **Najpierw zdjęcia, potem film (zawsze):** po wygenerowaniu klatek (startowych/końcowych) wyślij je użytkownikowi i CZEKAJ na wyraźną akceptację. Żadnej animacji/klipu wideo, dopóki użytkownik nie zaakceptuje klatek.
- Odpowiadaj po polsku.
- Po każdej zmianie w projekcie wideo aktualizuj tablicę Miro (`https://miro.com/app/board/uXjVESbL4Xw=`).
- Wideo: ZAWSZE najpierw Seedance 2.5 w 480p; dopiero gdy Seedance nie da rady (odrzucenie/zły wynik) – Kling 3.0. Topaz 1080p tylko na wyraźną prośbę.
- **Nie używaj i nie proponuj Higgsfield Motion Control (`hf_mult_motion_control`)** – użytkownik go nie chce.
- Zawsze bardzo dokładna weryfikacja klatka po klatce (szczegóły w skillu `reel-replicate`).
- Nie obchodź moderacji przerabianiem opisów; odrzucenie zgłoś, ewentualnie ten sam opis w innym modelu (Kling 3.0).
- Postęp i ID zapisuj w `docs/projekty/<projekt>/STAN.md`, commituj i pushuj na bieżącą gałąź.
- **Produkt zawsze 1:1 z prawdziwym (każde narzędzie):** każdy obraz/klip/upscale/montaż z produktem bardzo dokładnie sprawdzaj ze zdjęciami produktu pod każdym względem (kształt, kolory, materiał, detale, proporcje, rozmiar, spójność w ruchu). Szczegóły w skillu `reel-replicate`.
- **Kadr i poza jak u konkurencji (jeśli nie powiem inaczej):** odległość i wysokość kamery, kąt, wielkość obiektów w kadrze, miejsce postaci i jej poza (siedzi/stoi/klęczy, w którą stronę patrzy) 1:1 z konkurencją. Tło od użytkownika daje tylko wnętrze, nie kadr. Sprawdzaj przed wysłaniem klatki.
- **Każdy ruch 1:1 jak u konkurencji (jeśli nie każę zmienić):** żadnych dodatkowych „naturalnych” ruchów wymyślonych przeze mnie ani przez model. Najpierw zmierz ruch u konkurencji (sekunda po sekundzie), potem odtwórz go dokładnie i porównaj krzywe ruchu.
- **Żywe tło (zawsze):** świeczki, ogień w kominku/ognisku, lampki, światło z TV itp. mają się ruszać naturalnie przez cały klip, a ich światło ma migotać na ścianach i postaci – scena ma wyglądać jak prawdziwa, nie jak obrazek ruszający się tylko częściowo. Wypisz żywe elementy w opisie do modelu, zmierz po wygenerowaniu, że się ruszają; nie odwracaj/zapętlaj w tył klipów z ogniem. Szczegóły w skillu `reel-replicate`.
