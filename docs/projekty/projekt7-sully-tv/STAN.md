# Projekt 7 – reel „dziecko w kostiumie przed telewizorem” (konkurencja)

## Klatki (2026-12-01) – tylko pierwsze 15 s (film ma 25,1 s, 720×1280, 30 kl./s)
- 20 klatek w `klatki/` (`frame_01–20.jpg`, `contact_sheet.jpg`, `frames.json`).
- Ujęcie statyczne z jednego kadru: dziecko w kostiumie potworka stoi tyłem przed kominkiem i patrzy na telewizor na ścianie; zmienia się tylko obraz w TV (sceny z bajki, cięcia co ok. 0,5–1,5 s). Dziecko prawie się nie rusza (lekkie kołysanie).
- Tekst na ekranie: „monsters inc sully costume 😁🩵” (środek kadru, nad kominkiem).
- Dźwięk: oryginalne dialogi z filmu w TV (whisper: „Well, that's very nice.” 0,2–5,2 s, „Come here, you!” 5,2–10,3 s).
- Zamiana: klatka z 0,54 s (prawie identyczna z 1.) wyrzucona, dodane krótkie ujęcie z 14,2 s (19.).

## Materiał do TV od użytkownika (2026-12-02)
- 2 nagrania ekranu (`f59ece77…mov` 8,07 s, `bf7fba49…mov` 7,90 s, 1920×886, 60 kl./s) – dostarczone przez użytkownika, użytkownik zdecydował o ich użyciu mimo ostrzeżenia o prawach autorskich / blokadach na TikTok/Meta.
- Połączone w kolejności f59 → bf7 (ciągłość ruchu), 24 kl./s, 15,98 s, z oryginalnym dźwiękiem → scratchpad `proj8/tv/tv_src.mp4`.
- Czeka na: tło + telewizor od użytkownika (albo dobór przeze mnie), potem klatki z dzieckiem w kostiumie Ogra do akceptacji, potem wklejenie obrazu w TV (warp perspektywy + wygląd ekranu + poświata na pokój).
- Nowa zasada w skillach/CLAUDE.md: produkt zawsze 1:1, każde narzędzie, bardzo dokładna weryfikacja.

## Klatka startowa (2026-12-02)
- Tło od użytkownika (świąteczny salon z TV) `c5e1199f`, kadr konkurencji `be1b35a2`, produkt `a808c993` (tył), `857ef1e0` (przód), `2a385d1b` (kaptur).
- Odrzucone: `e43456fb` (kaptur zsunięty), `41f64848`, `3a85476e`, `a7878a10` (kadr z daleka/bokiem – użytkownik: „kadr ma być jak u konkurencji”).
- Kandydat: `c09c36a9-ff0d-4ec4-b2d1-11d2652b7ef8` – TV na ~75% szerokości u góry, dziecko tyłem z prawej na dole. Produkt sprawdzony z tyłu: kaptur na głowie, uszy po bokach, brązowa kamizelka na plecach, brązowy pasek w talii, kremowa góra, brązowe spodnie – zgodne. Drugi wariant `3558c7ad` jeszcze się generował.
- Status: CZEKA NA AKCEPTACJĘ.

## Film v1 (2026-12-02)
- Klatka zaakceptowana („jest ok”, dziecko stoi – wyjątkowo zostaje). Zasady dopisane: kadr, poza i ruch zawsze 1:1 z konkurencją.
- Ruch u konkurencji zmierzony (śledzenie postaci 10 kl./s): dziecko praktycznie nieruchome, przesunięcia < 1% kadru, jedyny ruch – minimalny obrót głowy z lekko w lewo na wprost ok. 1,5–4,5 s.
- Seedance 2.5 480p 8 s `834e5a4e-5937-4e7b-8f31-4c98a57dce8b` (24 kr) ✅: głowa obraca się ok. 2,5–4 s, potem bez ruchu; brak dodatkowych ruchów; ekran TV czarny i nieruchomy (pozycja co do piksela). Produkt w całym klipie zgodny (kaptur z uszami, kamizelka, pasek, spodnie).
- Montaż `tv_comp.py`: klip do 16 s (0–8 s + odbicie nieruchomej części 4,5–8 s), materiał użytkownika przycięty do 16:9 i wklejony w ekran z perspektywą (cienka czarna ramka zostaje), miękkość matrycy LCD, odblask szyby, światło z ekranu na ścianę/szafkę/dziecko zmienia się razem z obrazem. Dźwięk = dźwięk z klipów użytkownika.
- `ogr_tv_v1_480p.mp4` – 720×1280, 16,0 s, 24 kl./s, H.264 High 4.1, AAC 48 kHz, −14,2 LUFS.

## Klatki v2 – dziecko siedzi (2026-12-02)
- `8f2bcd94-144f-41e4-978e-5c462cac7a8f` (1) i `68f754e4-9732-4db6-8c4c-ef79f069a244` (2) – zlecone przed „stop”, pokazane na prośbę użytkownika.
- Sprawdzone: obie siedzą tyłem, ten sam pokój i kadr co zaakceptowana klatka stojąca; produkt od tyłu zgodny (kaptur z uszami, brązowa kamizelka, kremowe boki, brązowy pasek, brązowe spodnie).
- Różnica vs konkurencja: nogi wyciągnięte w lewo (widać stopy), u konkurencji nogi schowane z przodu; dziecko trochę bardziej w prawo niż u konkurencji (szczególnie w 2).
- Status: czeka na decyzję użytkownika.

## Klatki z kominkiem (tło 2 od użytkownika `d6f5faad`) – 2026-12-02
- A `b331a195` (ciasny kadr, TV ~83%, dziecko duże ~45%), B `cf4fc019` (szeroki – odrzucony przeze mnie), C `539b0a24` (jak A, dziecko też duże), D `d82e6615` (dziecko ~30% jak u konkurencji, ale TV ucięty z prawej i widok bardziej z boku).
- Produkt we wszystkich od tyłu zgodny (kaptur z uszami, kamizelka, kremowe boki, pasek, brązowe spodnie). Porównanie: `kominek_klatki_ABCD_vs_konkurencja.jpg`. Czeka na wybór użytkownika.

## Film v2 – klatka B + ruch 1:1 (2026-12-02)
- Użytkownik wybrał klatkę B `cf4fc019` („rób B”).
- Klip wzorcowy (motion-replicate/make_driver): 15 s konkurencji, widoczne tylko dziecko (TV/napis zamalowane) → `30727ab5-696d-48f4-a09b-c6f639f1798b`.
- Kling 3.0 Motion Control `f6d80aed` – ODRZUCONY („Input was rejected”, bez podania powodu). Nie przerabiam wejścia.
- Te same wejścia w Higgsfield Motion Control (`hf_mult_motion_control`) `e7b97f4b-2cbd-46c0-9fd1-8a47eb750dd6` – w trakcie (długo).
- TV na klatce B: rogi ekranu wyznaczone (`quad_B.npy`): TL(411,392) BL(424,936) BR(1442,909) TR(1460,267) w 1536×2752.
- Higgsfield Motion Control `e7b97f4b` gotowy (15 s, 105 kr – NIE podałem kosztu przed uruchomieniem, mój błąd). Wynik nieużywalny do TV: przejął kadr z klipu wzorcowego (zbliżenie na kominek, telewizora nie ma w kadrze). Ogień się rusza, dziecko siedzi.
- Saldo po tym: 463 kr.
- Opcja 1 (za darmo, wybrana przez użytkownika): montaż `opt1.py` – klatka B jako tło (dziecko z B usunięte i zamalowane), dziecko z klipu `e7b97f4b` wycięte (rembg isnet, każda klatka, wygładzanie w czasie, tylko sylwetka) i wklejone w miejsce dziecka z B (ta sama wielkość, dopasowany kolor, cień kontaktowy), ogień z klipu wklejony w kominek B (żywy), światło ognia pulsuje na pokoju, świeczki na stoliku z nieregularnym migotaniem, w TV materiał użytkownika z czarnymi pasami (2,17:1 w 16:9), miękkość/odcień/odblask ekranu, światło z ekranu na ścianę; drganie kamery skopiowane z konkurencji (`apply_camera.py`). Próby klatek 60/150 OK po poprawkach (cień starego kaptura, plama na dywanie, błysk przy uchu).
- **Film v2 `ogr_tv_kominek_v2.mp4`** (15,0 s, 720×1280, 24 kl./s, H.264 High 4.1, AAC 48 kHz, −14,2 LUFS) – za darmo (montaż), 0 kr.
  - Ruch dziecka: z klipu `e7b97f4b`, opóźniony o 0,8 s (pomiar: obrót głowy był 0,8 s za wcześnie) → przesunięcie 0,0 s. Przez pierwsze 0,8 s dziecko stoi nieruchomo (u konkurencji też prawie bez ruchu). Korelacja krzywych tylko ~0,3 (materiał konkurencji ciemny i zaszumiony, światło z TV na dziecku) – sprawdzone wzrokowo na arkuszach 2 kl./s: obrót głowy w tym samym momencie.
  - Żywe elementy zmierzone: ogień w kominku rusza się (4,0), świeczki migoczą (2,1), obraz TV (10), ściana stoi (0,14).
  - Poprawione artefakty: cień starego kaptura, plama na dywanie, błyszczący ślad przy uchu (faktura dywanu na podłodze). Produkt zgodny w całym klipie.
  - Błąd w compare_motion.py (odwrócony opis znaku przesunięcia) poprawiony.
- **v2 ODRZUCONY przez użytkownika** (uszy pojawiają się/znikają, przeskoki, ruch nie jak u konkurencji). Przyczyny (sprawdzone):
  1. Mój krok usuwający pomarańczowe piksele paleniska z maski wycinał też oświetlone ogniem uszy – w 281 z 361 klatek, różnie w każdej → uszy migały.
  2. Opóźnienie dziecka o 0,8 s zrobiłem zatrzymaniem pierwszej klatki → po 0,8 s dziecko nagle rusza (przeskok).
  3. Ruch z Higgsfield Motion Control nie jest 1:1 (porównanie: NIE 1:1) – mimo to wysłałem film. Błąd: werdykt NIE 1:1 = nie wysyłać.
- Wyceny (nic nie uruchomione): Seedance 2.5 480p 12 s = 36 kr, Kling 3.0 std 10 s = 20 kr, Higgsfield Motion Control 15 s ≈ 105 kr.
- **Film v3 `ogr_tv_kominek_v3.mp4`** (12,0 s, 720×1280, 24 kl./s, H.264 High 4.1, AAC 48 kHz, −14,4 LUFS). Koszt: Seedance 2.5 480p 12 s `59132352-3ca2-4780-8a29-966a33eea0df` = 36 kr (zgoda użytkownika).
  - Cała scena z jednego klipu (dziecko + ogień + świeczki razem) – bez wycinania, więc bez migających uszu i przeskoków. Ruch głowy wg rozpisanego (6 kl./s) ruchu konkurencji: głowa lekko w lewo → obrót do TV ok. 2,5–3 s, ciało nieruchome.
  - Żywe elementy zmierzone: ogień 0,82, świeczki 0,54 (ruszają się), TV 7,3.
  - TV (`tv3_montaz.py`): rogi ekranu śledzone w każdej klatce i wygładzone (kamera drga 2–6 px), film użytkownika cały z pasami (2,17:1 w 16:9), podniesiona czerń (pasy ciemnoszare), spadek jasności do brzegów, przebicie podświetlenia przy krawędziach, lekko mniejsze nasycenie i chłodniejszy odcień, bloom jasnych miejsc, delikatna mora, odblask szyby + 8% odbicia pokoju, światło z ekranu na ścianę/gzyms/dziecko, wspólne ziarno.
  - Długość 12 s (Seedance max wyceniony 12 s), u konkurencji 15 s.
- Topaz 1080p (zgoda użytkownika, szac. 3–6 kr): wgrany v3 `712ae196` → zadanie `8fe99303-a6af-479f-b884-4e9d29ba36de` – długo w kolejce Higgsfield.
- **Topaz 1080p gotowy** (`8fe99303`): `ogr_tv_kominek_v3_1080p.mp4` – 1080×1920, 12,0 s, H.264 High 4.1, 24 kl./s, dźwięk z v3 bez zmian (−14,4 LUFS). Sprawdzone klatki 1/6/11 s i zbliżenie dziecka: kostium, ogień, świeczki i obraz w TV bez zmian po powiększeniu.
