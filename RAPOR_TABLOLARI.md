# Rapor Tabloları

Grup numarası: 7  
Public GitHub deposu: https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama  
Ortam: Windows 11, Python 3.12.10, Django 5.2.19, pytest 8.4.2, pytest-django 4.14.0, selenium 4.52.0, Google Chrome 158.0.8127.88 (headless)  
Son test komutu: `python -m pytest -v` (Terminal 1'de `python manage.py runserver 127.0.0.1:8000` açıkken)

Teslim edilen kod ve testler, GitHub'daki projeyle uyumludur.

Commit bağlantılarının ortak öneki: `https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/`

## 1. Senaryolar, testler ve son durum

| Senaryo | Beklenen sonuç | Test adı / araç | Sonuç |
|---|---|---|---|
| S1 | Form ve `Öğrenci numarası giriniz.` mesajı görünür; sonuç kartı yoktur. | `test_s1_page_heading`, `test_s1_page_has_get_search_form`, `test_s1_page_has_student_no_input`, `test_s1_page_has_search_button`, `test_s1_page_shows_guidance_message`, `test_s1_page_has_no_result_card` / pytest-django; `test_s1_initial_page_shows_form_and_guidance` / Selenium | 7 test geçti |
| S2 | `20260001` için Ada Deniz ve numarası görünür. | `test_s2_finds_first_student_by_number` / pytest; `test_s2_query_shows_ada_deniz` / pytest-django; `test_s2_user_finds_student_from_initial_page` / Selenium (ilk açılıştan başarılı sorguya geçiş akışı) | 3 test geçti |
| S3 | `20260002` için Ege Kaya görünür. | `test_s3_finds_second_student_not_fixed_to_first` / pytest; `test_s3_query_shows_ege_kaya` / pytest-django | 2 test geçti |
| S4 | `99999999` için `None`; bulunamadı mesajı, sonuç kartı yok. | `test_s4_unknown_number_returns_none` / pytest; `test_s4_unknown_number_shows_not_found_without_card` / pytest-django; `test_s4_user_sees_not_found_for_unknown_number` / Selenium | 3 test geçti |
| S5 | `2026` tam numarayla eşleşmez; `None`. | `test_s5_partial_number_does_not_match`, `test_s5_leading_zero_is_part_of_the_number` / pytest | 2 test geçti (ilk çalıştırmada geçti; kod değişikliği gerekmedi) |
| S6 | Boş sorgu için `None`; numara girme mesajı, sonuç kartı yok. | `test_s6_empty_query_returns_none` / pytest; `test_s6_empty_query_shows_guidance_without_card` / pytest-django | 2 test geçti |
| S7 | Aynı tarayıcıda `20260001 → 20260002 → 99999999`; sonuç yenilenir, son adımda eski kart kalmaz. | `test_s7_consecutive_queries_update_result_in_same_flow` / Selenium | 1 test geçti (ilk çalıştırmada geçti; kod değişikliği gerekmedi) |
| S8 | Kaynak liste, kayıtlar ve sıra korunur; tekrar sorgu aynı sonucu verir. | `test_s8_queries_do_not_change_source_records_or_order`, `test_s8_repeated_query_gives_same_result`, `test_s8_changing_returned_record_does_not_change_source` / pytest | 3 test geçti |
| E1 | Dış boşluklar temizlenir: `  20260001  ` için Ada Deniz bulunur; yalnız boşluk girilmesi boş sorgu sayılır. | `test_e1_surrounding_spaces_are_ignored`, `test_e1_only_spaces_counts_as_empty_query` / pytest-django; `test_e1_user_finds_student_with_surrounding_spaces` / Selenium | 3 test geçti |

Son toplu çalıştırma: **26 passed** (12 görünüm, 9 birim, 5 tarayıcı testi).

## 2. İki RED–GREEN döngüsü

| Senaryo | RED commit bağlantısı ve başarısızlık nedeni | GREEN commit bağlantısı ve sonuç |
|---|---|---|
| S1 | [a463d04](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/a463d04) — 7 testten 6'sı kaldı: sayfa başlığı hâlâ `Başlangıç sayfası`; form, `student-no` alanı, `search-button` ve `search-message` yoktu. Selenium testi `'Başlangıç sayfası' != 'Öğrenci Sorgulama'` ile kaldı. | [5888755](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/5888755) — Şablona başlık, GET formu ve yönlendirme mesajı eklendi; testler değiştirilmeden 7 test geçti. |
| S3 | [3b6777a](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/3b6777a) — S2'deki en küçük kod (`return students[0]`) her sorguda ilk kaydı döndürdüğü için `20260002` sorgusunda Ada Deniz geldi; birim ve görünüm testi kaldı (`'20260001' == '20260002'`). | [d262372](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/d262372) — Numaranın tam eşleşmesiyle arama yazıldı, eşleşme yoksa `None` döner; 12 testin tamamı geçti. |

## 3. Üyeler, GitHub hesapları ve katkılar

| Ad soyad | Öğrenci numarası | GitHub kullanıcı adı | Somut katkı | Commit bağlantısı |
|---|---|---|---|---|
| Beliz Balbal | 240229075 | BelizBalbal | Depo kurulumu ve başlangıç kaydı; S1 görünüm ve Selenium testleri, başlangıç ekranı şablonu | [27d4d7e](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/27d4d7e), [a463d04](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/a463d04), [5888755](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/5888755) |
| Süeda Azra Çakır | 230229040 | AzraCakir | S2 birim/görünüm/Selenium testleri ve ilk başarılı sorgu akışı; `find_student` ilk sürümü, view ve sonuç kartı; S3 testleri ve tam eşleşme araması | [81e6328](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/81e6328), [92b5a17](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/92b5a17), [1db627a](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/1db627a), [3fee14b](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/3fee14b), [3b6777a](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/3b6777a), [d262372](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/d262372) |
| Hatice Tecir | 230229069 | haticetecirr | S4 testleri ve bulunamadı durumu; S5 kısmi eşleşme ve baştaki sıfır testleri; S6 testleri ve boş sorgunun ele alınması | [bab55ec](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/bab55ec), [60b13f0](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/60b13f0), [51cbecd](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/51cbecd), [3d3c780](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/3d3c780), [8697f08](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/8697f08) |
| Arda Kundak | 230229060 | ardakndk66 | S7 ardışık sorgu Selenium akışı; S8 kaynak verinin korunması testleri ve kaydın kopyasının döndürülmesi | [dfcd27e](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/dfcd27e), [8639b3a](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/8639b3a), [415958a](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/415958a) |
| Halil İbrahim Şamlı | 230229035 | Halilibrahimsml | E1 boşluk temizleme testleri ve view değişikliği; tarayıcı yardımcı metodunun sayfa yüklenmesini beklemesi; rapor tabloları ve çalıştırma README'si | [af9bf5d](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/af9bf5d), [b67a08c](https://github.com/BelizBalbal/odev3-tdd-ogrenci-sorgulama/commit/b67a08c) |

Eşli çalışma rolleri: Her parçayı geliştiren üye testleri ve kodu yazdı; zincirdeki bir sonraki
üye o parçanın kod incelemesini yaptı: Beliz'in S1 parçasını Azra, Azra'nın S2–S3 parçasını
Hatice, Hatice'nin S4–S6 parçasını Arda, Arda'nın S7–S8 parçasını Halil, Halil'in E1 ve rapor
parçasını Beliz inceledi.

Tablolar bir uygulama görüntüsü, bir RED–GREEN karşılaştırması ve son toplu test
çıktısıyla desteklenir.
