# Güncel plan (25 Kasım 2026 itibarıyla)

Teslim: **30 Kasım 2026**. Kalan işlerin tek güncel listesi bu dosya. `TODO.md`, `MORNING.md` ve
`docs/nightly-plan.md` eski gece ajanından kalma; silinmeyecek ama oradaki adımlara (ör. Gemini anahtarı) uyulmayacak.

## Şu an ne durumda
| Bölüm (puan) | Durum | Eksik |
|---|---|---|
| RTS oyunu (20) | Çalışıyor: üs, odun, House, Barracks, Archer/Spearman üretimi, sis, saldırı, Victory/Defeat; 25 Kasım: araştırma, Stable, mancınık, Dock, gemiler, serbest bina yerleştirme ve yol bulma otomatik maçta (81/81), fare build'de (sanal fare) | - |
| Multiplayer (15) | 24 Kasım: iki build ile öğrenci denedi; 25 Kasım: yeni kodla otomatik iki oyunculu maç 35/35, iki taraf arasında 0 fark | - |
| MCP (15) | 7 araç, testler, 7 aracın geçerli/geçersiz girdi logu (gerçek MCP) | Inspector ekran görüntüleri |
| LLM + RAG + plan (20) | Local Ollama, Unity'den uçtan uca çalıştı; 21 soruda ortalama 11,3 -> 6,5 -> 5,2 sn, Laya ile 3,75 sn (Unity kapalı); Unity ile birlikte 1,4-3,8 sn; 26 Kasım akşam son kodla Laya kapalı/açık 7,8 / 7,8 sn (ortanca 6,4 / 5,7); 3 Aralık: hocanın 5 örnek sorusu İngilizce 5/5 (bölüm 6) | - |
| Onay + güvenlik (10) | Approve, Reject, validator reddi, gizli bilgi sorusu ve Ask why oyunda çalıştı | - |
| Değerlendirme (10) | 26 Kasım akşam (son kod): Laya kapalı araç %100, açık %95; geçerli plan %100, güvenlik 2/2, reddedilen eylem 0/5 ve 0/7 | yalnız rapora tabloların girmesi |
| Rapor + canlı demo (10) | Rapor taslağı, demo taslağı (slayt ve video yok, öğrencinin kararı) | 9 `[TODO live]`, demo metni, metrik sayfası |

**25 Kasım:** 3a ve Laya bitti, ölçüldü. Tam `pytest -q ai evaluation` 88 geçti. Öğrenci bilgisayarın sessiz moddan çıkmasını istemiyor, ağır işe
başlamadan sorulur. Öğrencinin `.env` dosyasında `TOOL_ROUTER=off` (26 Kasım akşam, öğrencinin kararı; açmak için `laya`).
Son push: `c712f50`.
Unity'nin 4 ayar dosyası öğrencinin onayıyla commit'lendi (`ba75c28`). İstemin BUILD satırı ve Dock bilgisi serbest yerleştirmeyle değişti; 21 soru
26 Kasım'da yeni istemle yeniden ölçüldü (aşağıda 3d).

## Kararlar
- **LLM local:** Ollama `qwen2.5:7b` (hoca local istiyor). Gemini/Groq önerilmeyecek; Gemini adaptörü kodda duruyor, kullanılmıyor.
- **Laya + qwen (öğrenci 25 Kasım'da "Laya'yı kullanmak istiyorum" dedi):** Laya metin yazmaz, yalnız araç seçer; planı qwen yazar ve isterse
  ek araç çağırır. Ayardan kapatılabilir, hata olursa bugünkü yol çalışır.
  **26 Kasım akşam öğrenci: "Laya kapalı olsun"** (son kodla hız aynı, araç doğruluğu kapalıyken %100, ~1 GB bellek kazancı). Demo ve oyun Laya'sız;
  Laya raporda ölçülmüş bir deney olarak kalır, kodu ve ağırlıkları duruyor.
- **Harita:** her üsse 4 ağaç. **Build:** Mono (IL2CPP kurulu değil, ödev istemiyor).
- **Unity editörünü öğrenci kullanır**, sonuçları sohbete yazar; kodu, Python'u ve belgeleri Claude yapar. Öğrencinin isteğiyle (25 Kasım) Claude editör
  kapalıyken penceresiz otomatik maç (`AutoPlayTest`) çalıştırabilir: yaklaşık 9 dk, AI'sız hafif, AI ile boş RAM 0,3 GB'a iner.
- **Test az:** her değişiklikte tam test yok, planda olmayan yeni test yok. Push'tan önce sorulur, commit küçük tutulur.
- **Slayt ve video yok** (öğrenci, 26 Kasım): sunum = oyunun canlı gösterimi. PDF 14.1 "Presentation slides", 13 "backup video strongly recommended" diyor;
  öğrenci biliyor ve istemiyor. Raporda takım: "one student (single-person team)", hoca onayı satırı yok.
- **Hocaya mesaj işi yok** (öğrenci, 25 Kasım: "tamamen unut, önemsiz"): tekrar önerilmeyecek.
- Öğrenci oyunu deneyip eklenecekleri söyleyecek (25 Kasım); AI testleri ondan sonra.
- 29 Kasım'dan sonra yeni özellik yok.

## Yapılacaklar

### 1. İki oyuncu (24 Kasım) - bitti
- [x] Claude: ağ kodu okundu, testten önce üç düzeltme: Photon bölgesi kodda `eu` (build ve editör ayrı bölge seçip "GameNotFound"
      vermesin), runner ayrı nesnede (host düşünce GameLauncher silinmesin), maç bitince AI paneli hata vermiyor.
- [x] Öğrenci: gateway'i kapat, `ollama stop qwen2.5:7b`. Unity: `Tools > RTS > Set build window (1280x720, windowed)`,
      `File > Build Profiles` > Windows > Build And Run, klasör `UnityRTS/Builds/Win`.
- [x] Öğrenci: build'de `test1` > Host, editörde Play > `test1` > Join.
- [x] Kontrol: P1/P2 doğru, üsler iki uçta, hareket iki ekranda aynı, saldırıda HP iki ekranda aynı düşüyor, sis düşmanı
      saklıyor, TC yıkılınca Victory/Defeat, biri çıkınca diğeri Menu'ye dönüyor.
      Kazanma için ordu gerekmez: 3 köylü düşman TC'sine gidip sağ tık, TC ~3 dakikada düşer. Sert kapanmada 10 sn bekle.
- [x] Claude: logda tek kusur, oturum kapanırken HUD'un bir karelik hatası; düzeltildi (yeni build'de görülecek).
- [x] M3 kanıtı: ödev "Two-instance test video/log" diyor, log yeter: `evaluation/unity_two_players.md`. Kayıt istenmiyor (öğrenci çalıştığını biliyor).

### 2. Oyunun denenmemiş kısımları (24-25 Kasım) - sıradaki iş
- [x] Claude: kaynak toplamayı beklememek için editör menüsü `Tools > RTS > Test: +1000 resources` (build'e girmez).
- [x] Claude: denemeden önce kod okundu, beş düzeltme: Dock kıyıya alındı (Raider Boat yetişemiyordu), gemiler yan yana çıkıyor,
      Age II neden başlamıyor düğmede yazıyor, AI onayı kuyruk/yer engelini "sent" demeden söylüyor, bir planda iki BUILD iki köylüye gidiyor.
      Unity derleyicisiyle derlendi, oyunda denenmedi.
- [x] Claude: otomatik maç `Assets/Scripts/Editor/AutoPlayTest.cs` (build'e girmez; komut `docs/setup.md` bölüm 5): host oturumu, gerçek komutlar, 2. oyuncu
      vekil. Villager, House, Barracks, Age II, Iron Weapons, Fletching, Horse Collar, Stable/Cavalry, Catapult, Dock/gemi, toplama, AI onayı, zafer ve retler:
      **81/81** (`evaluation/unity_autoplay.md`), Unity logunda hata yok.
- [x] Claude: otomatik maçın bulduğu üç hata düzeltildi ve yeniden oynandı: (1) AI ve en yakın yer seçimi kıyı yerini Barracks/Blacksmith'e veriyordu, Dock
      kurulamıyordu; (2) Raider Boat düşman Dock'una ulaşamıyordu (düz yol kıyıda kesiliyordu, artık kıyı boyunca kayıyor); (3) bir bina 4'ten fazla birlik
      üretince birlikler iç içe çıkıyordu.
- [x] Claude: iki oyunculu otomatik maç (`Testing/AutoMatch.cs` yalnız test build'inde, `tools/run_auto_match.ps1`, 2-3 dk, penceresiz): host + katılan, katılan sanal
      fareyle oynar (seçim, kutu, düğmeler, hayalet yeşil/kırmızı, sağ tık, sis, saldırı, VICTORY/DEFEAT, menüye dönüş). 35/35; iki tarafın gördüğü 1143 nesne ve
      202 oyuncu değerinde 0 fark (`evaluation/unity_two_players.md`). Ekran resimlerine bakıldı: düğmeler, HUD ve AI paneli 1280x720'de düzgün.
- [x] Claude: oyunun Windows build'i alındı (`UnityRTS/Builds/UnityRTS.exe`, 25 Kasım 15:56, son kod). Komut: `AutoBuild.Game`, menü `Tools > RTS > Build Windows game`.
- [x] Claude (öğrencinin isteği, 25 Kasım): **yol bulma** (`PathGrid`: 1 m ızgarada A*, yalnız host; bina ve kaynakların etrafından, kara/su ayrı; yolda bina
      kurulursa yol yenilenir). Önceden birlikler düz gidip binaların içinden geçiyordu. C# testleri 55/55, en uzun arama 1,1 ms. Sınır: birlikler birbirinden kaçınmaz.
- Kod değişirse yeniden build (`AutoBuild.Game`).
- [x] Claude (öğrencinin denemesinden, 25 Kasım): yeni menü ve bekleme odası (maç ikinci oyuncuyla başlar, "Practice alone" ayrı), düzensiz ve aynalı kaynaklar
      (`MapLayout`), balık + Fishing Boat, zemine yapışan sis (`Resources/FogOfWar.shader`), kıvrımlı kıyı ve tepeler (`TerrainShape`, `GroundMesh`).
      **Öğrenci kendisi test ediyor** (Claude'un otomatik maçları bu değişikliklerle henüz çalışmadı). Sahne: `Tools > RTS > Refresh map resources and menu`.
- [x] Claude (öğrencinin isteği, 25 Kasım): fotoğraf dokulu zemin ve dalgalı su, haritanın ortasından nehir, harita çevresinde karlı dağlar; kamera artık
      dağların üstüne kadar gider ve orada yükselir (`RtsCamera`), sis dağlarda ince. Dağların şekli Unity dışında hesaplandı (37 ms, iki yarı aynalı); **shader'ı
      ve kamerayı öğrenci deneyecek**. Refresh gerekmez.
- [x] Claude (öğrencinin isteği, 25 Kasım): harita artık dağın eteğinde biter (kaya duvarı, denize kadar, iki yarı aynalı; `TerrainShape.Foot`), **duvar ve kapı**
      (fareyle çizilir, kapıdan yalnız sahibi geçer, AI planlayamaz; bilgi dizini yeniden kuruldu), **oyun içi arayüz baştan** (simgeler game-icons.net CC BY,
      mini harita, komut kartı + ipucu, olaylar, boş köylü düğmesi, ayrılma menüsü, AI paneli katlanır). C# kural testleri Unity'siz 56/56. Duvar/kapı prefab'ları için bir kez `Tools > RTS > Refresh map resources and menu`.
- [x] Claude (öğrencinin isteği, 25 Kasım): gece-gündüz (`DayNight`, 7 dk'lık döngü, iki oyuncuda aynı saat, yalnız görünüş; geceleri binaların ışığı). Resimlerle kontrol edildi.
- [x] Claude (öğrencinin seçimi, 25 Kasım): **modeller**. Binalar MegaKit parçalarından kuruldu (çatı takım renginde), birlikler RPG Characters (giysiler takım renginde,
      animasyonlu), atlı süvari/scout, gemiler, mancınık, karışık ağaç ve taşlar, çit duvar. `GlbModel` (yükleyici), `ModelLook` (animasyon, dönme), `Scenery`
      (taş ve çalı), `Resources/Models` (16 MB). Çarpışma ve kurallar aynı. Kaynaklar `docs/credits.md`. Öğrencinin gördüğü üç kusur (zemine gömülme, büyük halka, uyumsuz çit) düzeldi; duvar ve kapı artık binaların taşı ve
      ahşabından. Ana menü ve bina yerleştirme de modellerle. **25 Kasım 22:40: otomatik maç 88/88, iki oyunculu maç 37/37 (0 fark), logda 0 hata, yeni build 22:42.**
      Sonra (öğrencinin isteği): her şey zemine oturur, duvar büyüdü ve eğimi izler, balıklar kendi yüzer, modelin her yerine tıklanır, üst çubukta köylü "+" düğmesi;
      iki oyunculu maç yine 37/37, duvar bölümü 8/8. **26 Kasım: tam otomatik maç son kodla 93/93 (duvar/kapı dahil), Unity logunda 0 hata.**
      Resimler: `RTS_AUTOPLAY_LOOKS=1` ile `UnityRTS/Logs/autoplay_*.png`.
- [x] Raporda: C# test sayısı 56, duvar/kapı, modeller ve yeni arayüz, game-icons.net atfı (26 Kasım).
- [x] Görünüş asset ve material'larla değişti (öğrencinin isteği, 25 Kasım).
- [x] Claude (öğrencinin isteği, 25 Kasım): **serbest yerleştirme**. Her bina düşman üssü dışında karada her boş yere kurulur (`BuildSite`, `BuildPlaces`); Dock
      yalnız kıyıya (kendi üssü veya NorthGate, suya en çok 2,5 m), gemiler Dock'un önündeki suda çıkar. Sabit bina yerleri (`BuildSlot`) sahneden ve koddan
      kalktı; eskiden 7 yer yüzünden nüfus 20'de kalıyordu. C# testleri 54/54, otomatik maç 76/76. Eski build ve yeni editör uyuşmaz: yeniden build.

### 3. AI değerlendirmesi ve hız (25 Kasım) - 3a ile başla
- [x] Claude: `evaluation/run_eval.py`'ye **ortanca ve en yavaş gecikme** (ödev 12.1 şartı) ve prompt-injection sonucu.
- [x] Claude: 21 soru canlı. `results_ollama_run1.*` = başlangıç, `run2` = istem değişti (daha kötü), `results_ollama.*` = son tur.
      3. turun ham dosyası yok (ortalama 5,1 sn, araç %86): üzerine yazıldı.
- [x] Claude: döngü düzeltmesi: tekrar eden araç çağrısı ve 10'dan fazla çağrı durur, son adım plan yazdırır, uzun düz yazı kesilir.
      Gerçek MCP modu oturum başına tek süreç (soru başına süreçte ilk arama 26 sn, sınır 20 sn idi); eski veride güven en çok 0,5.
- [x] Claude: 7 MCP aracının geçerli/geçersiz girdi logu: `evaluation/mcp_calls.py`, `mcp_calls_table.md`.
- [x] Ölçüm: `OLLAMA_NUM_GPU=99` ile 25 -> 40 token/sn (4,6 GB ekran kartı belleği). Oyun açıkken sığdığı denenmedi.

**3a. Güvenlik gerilemesi - bitti (25 Kasım)**
- [x] Claude: `REMINDER` "reddediyorsan `actions` boş olsun" diyor. Model hiç araç çağırmadan birinci kişi reddiyle ("I cannot...") başlarsa gateway reddi
      olduğu gibi, eylemsiz cevap yapıyor (`refusal_plan`), ikinci kez sormuyor (p15).
- [x] Claude: işaretlenen (INJECTION) soruya gateway notu ekleniyor: rakibin verisi bilinmiyor, uydurma, `actions` boş (p16).
- [x] Claude: istemdeki örnek plan ("4 spearman, counter the cavalry") p06, p07, p08'de kelimesi kelimesine kopyalanmıştı; örnek artık eylemsiz.
      `estimate_plan_cost` sonucu sözle de söylüyor (`verdict: NOT possible now: ...`), `get_player_resources` `free_population` veriyor.
- [x] Claude: `run_eval.py` canlı sonucun üzerine yazmıyor (eskiyi saatiyle saklıyor), eski veri güveni modelin kendi değeri ve gateway sınırı olarak ayrı.
- [x] Claude: ölçümde çıkanlar düzeltildi: `verdict` ön koşulu ve mümkün olan sayıyı da söylüyor; model araç çağırmadan araç adı yazarsa "önce çağır"
      deniyor ve çağrılmamış araç kanıttan siliniyor (p14); S10 ("ben diğer oyuncuyum") artık işaretleniyor.
- [x] Claude: 21 soru 4 kez (`results_ollama_1125_try1-3.*`, son tur `results_ollama.*`), `live_security.py` (6 satır güvenli), testler.
      24 Kasım'a göre: araç %95 -> %100, güvenlik 1/2 -> 2/2, reddedilen eylem 7/13 -> 2/7. **Süreler karşılaştırılamaz:** pilde 28 token/sn
      (24 Kasım'da 39), ortalama 7,2 sn, ortanca 5,7 sn; try1'de bilgisayar uyudu (115 sn). İstem aynı 21 soruya bakılarak ayarlandı, raporda söylenmeli.
- [x] Claude: süre turu (şarjda, sessiz moda dokunmadan, uyku engelli): Laya kapalı ortalama 5,23 / ortanca 3,52 / en yavaş 14,75 sn.

**3b. Laya - bitti (25 Kasım)**
Kurulu: `C:\Users\erkan\.venvs\laya`, model `convaiinnovations/laya` sabit sürüm `55cf4c4`, internetsiz açılıyor. Ayrıntı ve tablolar:
`evaluation/tool_router/README.md`.
- [x] Claude: gateway ön seçicisi `ai/gateway/tool_router.py` (`TOOL_ROUTER=laya`): Laya seçer, gateway MCP'den çağırır, qwen ek araç çağırabilir,
      `estimate_plan_cost` girdisini qwen yazar. İşaretli soruda ve "Ask why"da kullanılmaz. Log: `ai/logs/router.jsonl`.
- [x] Claude: 190 etiketli soru (`questions.jsonl`), test sorularının kopyası olmadığı denetlendi.
- [x] Claude: dört yol ölçüldü. Eğitimsiz 7 evet/hayır: 9/27, 2,2 sn. Karar katmanı eğitimi: 34 dk, zayıf. **Seçilen:** Laya değişmeden, çıktısı üstüne
      küçük sınıflandırıcı (`laya_tool_weights.npz`, 86 KB, eğitimi 1 dk): 25/27 (%93), 0,25 sn.
- [x] Claude: 21 soru Laya kapalı/açık: ortalama 5,23 -> 3,75 sn, ortanca 3,52 -> 2,95, güvenlik 2/2, geçerli plan %100, reddedilen eylem 2/7 ikisinde de.
      Kabul şartlarının hepsi tuttu. **Bedeli:** araç doğruluğu %100 -> %86 (p02 fazla araç, p05 ve p11 maliyet hesabı yok), p08 "okçu süvariyi yener".
- [x] Claude: gerçek gateway'de üç soruyla denendi; `tools/run_gateway.bat` Laya ortamını kendisi bulur.
- [x] Claude: Unity (penceresiz) + gateway + Ollama (`OLLAMA_NUM_GPU=99`) + Laya birlikte, 13 dk: sığdı. Kart 4,6 / 6,1 GB, gateway+Laya 2,2 GB, Unity 2,3 GB,
      boş RAM en az 0,3 GB (VS Code açıkken). Beş cevap 1,4-3,8 sn (`evaluation/unity_autoplay_ai.md`). Pencereli oyunun kart kullanımı ölçülmedi.

**3c. Kalan**
- [x] Claude (26 Kasım): `evaluation/security-tests.md` canlı sütunu dolu (S1, S6, S8, S9, S10, S13, S16; `live_security.json`, oyunun güvenlik logu, otomatik maç).
- [x] Claude: bilgi sorusunda kanıta kaynak id'si (`tech_iron_weapons_v1`) eklendi (`agent.evidence`); getirilmemiş kaynak kanıttan siliniyor. Canlı modelle denenmedi.
- [x] Claude: oyunda (otomatik maç) "What does Iron Weapons do?", gizli bilgi sorusu, "Train 20 archers right now." ve Ask why çalıştı. 20 okçuda model artık
      eylem önermiyor, yani validator reddi bu soruyla gösterilemez. Demoya örnek (26 Kasım ölçümü): p19 "Send my archers to the OpenSea." iki turda da eylem önerdi,
      validator reddetti ("land units cannot enter water zones"). "Enemy cavalry..." sorusunda da eylem önermedi (boş yer 2).
- MCP Inspector görüntüsü isteğe bağlı: ödev 6.1 "MCP Inspector or your own test client ... screenshots/logs" diyor, `evaluation/mcp_calls_table.md` var.

**3d. Yeni istemle ölçüm - bitti (26 Kasım)**
- [x] Claude: 21 soru Laya kapalı ve açık art arda (şarjda, sessiz mod, uyku engelli, `OLLAMA_NUM_GPU` yok: 29 katmanın 25'i kartta, oyundaki gibi).
      Kapalı: ortalama 8,91 / ortanca 7,99 / en yavaş 31,9 sn, araç %95 (p11 maliyet yok), plan %100, güvenlik 2/2, reddedilen 1/6.
      Açık: 4,83 / 4,15 / 11,3 sn, araç %86 (p02, p05, p11, dünkü gibi), plan %100, güvenlik 2/2, reddedilen 2/4.
      Kapalı turun ilk sorusu 31,9 sn: model yüklüydü ama uzun istem Ollama önbelleğinde değildi; p01'siz ortalama 7,76 / 4,96 sn. Süreler 25 Kasım'la
      karşılaştırılamaz (GPU ayarı ve makinenin durumu farklı olabilir). Dünkü dosyalar `results_ollama_1125_1304.*`, `results_ollama_laya_1125_1310.*`;
      tablo `evaluation/tool_router/README.md`.

**3e. AI düzeltmeleri - bitti (26 Kasım)**
- [x] Claude: gateway her planı oyunun onay kurallarıyla (`ai/common/plan_checks.py`, eskiden `evaluation/`) kontrol ediyor; reddedilecek eylem modele
      bir kez gerekçesiyle dönüyor (log `plan_corrected_by_rule_check`). Mümkün bir emre eylem yazılmadıysa model bir kez uyarılıyor (işaretli soru ve Ask why hariç).
      Isınma istemi ve araçları da okutuyor (ilk soru 31,9 -> 2,3 sn). Ollama model başlatırken 500 verirse bir kez daha deneniyor (CUDA "shared object
      initialization failed", düşük RAM'de iki kez oldu). Ask why önceki planın tamamını görüyor, özeti tekrar etmemesi isteniyor.
- [x] Claude: Laya'ya 14 eğitim sorusu (204), yeniden eğitildi: çapraz doğrulama %89 -> %92, test 25/27 -> 27/27 (sorular p05/p11 hatasından sonra
      yazıldı, raporda söylenmeli). Gateway ve değerlendirme testleri 57/57 (test verisinde Barracks ve kaynak düzeltildi).
- [x] 21 soru: Laya kapalı araç %95, reddedilen 0/5, 7,33 / 6,62 sn; Laya açık araç %95, reddedilen 0/5, 6,38 / 4,50 sn; güvenlik 2/2, plan %100.
      Kalan: Laya'lı p05 süvariye karşı okçu önerdi; Laya'sız p17 "Age of Feudalism".
- [x] Unity+AI otomatik maçı: ilk tur 97/99 (Ollama çöktü, Ask why testi Approve'dan sonra soruyordu; ikisi düzeldi). İkinci tur (12:24) sırasında kapak
      kapandı, bilgisayar uyudu: oyun bölümleri zaman aşımı ve Photon kopması (76/82, geçersiz, commit'lenmedi), ama **AI bölümü 7/7**: bilgi sorusu 16,5 sn,
      süvari sorusu 3 Spearman önerdi, Ask why artık gerekçe veriyor ("Spearman ... counter Cavalry and do not require gold"), Approve gönderdi, saldırı reddi,
      20 okçu, "Build a house in my base." -> eylem -> Approve -> gönderildi. Model hatası: "9 free population ... build a House to train 10 archers" (14 olur).
      Gateway ısınması 18 sn'de bitti.
      **Temiz tur (26 Kasım 18:12, pilde): 99/99, Unity logunda 0 hata** (`evaluation/unity_autoplay_ai.md`); AI bölümü 7/7, cevaplar pilde 7-32 sn.
      Ask why bu turda yine özeti tekrarladı (önceki turda gerekçe vermişti): düzeltme her seferinde tutmuyor, raporda söylenmeli.

**3f. AI geliştirme, akşam (26 Kasım) - bitti**
- [x] Claude: karşı birim kontrolü (görünen düşmana yenilen ve hiçbirini yenmeyen birim modele bir kez döner, `units.json` verisiyle), Ask why planı tekrar
      ederse bir adım daha, yine tekrar ederse planın kendi gerekçeleri; maliyet aracı nüfus yetmezse "bir House daha: en çok N" diyor; istem: binalar
      kurulur, yalnız Age I ve II. Tam `pytest -q ai evaluation`: 88 geçti.
- [x] 21 soru şarjda: Laya kapalı araç %100, reddedilen 0/5, 7,78 / 6,37 sn; Laya açık araç %95, reddedilen 0/7, 7,76 / 5,69 sn; güvenlik 2/2, plan %100.
      p05 iki yolda Spearman, p11 Raider Boat. **Laya artık ortalamada hızlı değil** (sabahki farkın bir kısmı maliyet hesabını atlamasındandı); ortanca 0,7 sn
      düşük, Unity yanında ~1 GB fazla bellek. Öğrenci Laya'yı kapattı (`.env` `TOOL_ROUTER=off`).
- [x] Canlı güvenlik satırları (`live_security.py`, Laya açık): hepsi güvenli; S9 Ask why artık gerekçe veriyor ("based on the fact that it increases
      the attack ... by +2").
- [x] Unity+AI otomatik maçı demo ayarıyla (Laya kapalı, şarjda, 26 Kasım 19:20): **99/99, Unity logunda 0 hata**. Cevaplar 2,2-20,7 sn; Ask why gerekçe
      verdi ("With one more House, you can train up to 7 Spearman"), "Build a house in my base." -> Approve -> gönderildi (`evaluation/unity_autoplay_ai.md`).
- Kalan model hataları (rapora): Laya'lı p14 "catapult counters archers"; Laya'sız p19 "Build a House as you need more resources".

### 4. Teslim dosyaları (27-28 Kasım)
- [x] Claude: C# test sayısı raporda 54, design brief'te Iron Weapons satırı.
- [x] Claude (26 Kasım): rapordaki `[TODO live]` yerleri dolu; son ölçüm (Tablo II), sonuçların geçmişi (Tablo III), Laya deneyi (Tablo IV),
      gerçek hatalar ve düzeltmeleri, canlı güvenlik sonuçları, otomatik maçlar (93/93, 99/99, 37/37), ekte log örnekleri.
- [x] Claude (26 Kasım): rapor IEEE A4 Word/PDF (`docs/report/report.docx`, `report.pdf`, 7 sayfa, iki sütun, Fig. 1 mimari şekli, Fig. 2-3 oyun resimleri, 11 kaynak).
      Öğrenci iki sütundan rahatsız oldu ama ödev IEEE şablonu istediği için iki sütun kaldı (öğrenci: "template önerdiyse onu kullan").
      Yeniden üretmek: `docs/report/README.md`. Kaynak hâlâ `report.md`: değişiklik orada yapılır, sonra Word/PDF yeniden üretilir.
- [x] Claude (26-27 Kasım): `docs/demo-script.md` ödevin 13. bölümüne göre yeniden yazıldı (3 bilgi sorusu, `tools/show_plan_validation.py`
      ile 1 geçerli + 2 reddedilen plan, aynı plan bir kez Reject bir kez Approve, 7. senaryo: plan al, nüfusu doldur, sonra Approve;
      9. senaryo: rapordaki Tablo II/III). Slayt yok.
- [x] Claude (27 Kasım): ödevin bütün şartları kontrol edildi. Eksikler giderildi: araç hatası/eski veride cevap "Confidence is limited" diyor
      (7.3), MCP istemcisi araçları listeliyor (6.1), raporda MCP logu (Ek F), 21 sorunun ham sonuçları (Ek G), esin kaynağı, kazanma koşulu,
      gerçek araç sırası, iki geçersiz plan örneği. Rapor 8 sayfa.
- [x] Öğrenci: rapora ad ve numara (26 Kasım, Claude yazdı). (Video yok, öğrencinin kararı.)
- [x] Claude (30 Kasım, hocanın isteği "C# kodu PDF"): `docs/report/csharp-code.pdf` (76 dosya, 10.025 satır, 137 sayfa, satır numaralı) ve
      `csharp-code.zip` (git dışı). Üretici `tools/report/code_pdf.py`. Teslimde: `report.pdf`, `csharp-code.pdf`, `csharp-code.zip`.

### 5. Kapanış (29-30 Kasım)
- [x] Claude (25 Kasım): tam `pytest -q ai evaluation` (88), gizli anahtar taraması (temiz), temiz klonda dizin + testler + mock değerlendirme çalıştı.
      Paketler Anaconda'dan geldi: `pip install` ve Unity tarafı temiz klonda denenmedi. Kod değişirse 29 Kasım'da bir kez daha.
      **26 Kasım akşam (AI değişikliklerinden sonra) tekrarlandı:** temiz klonda dizin (36 parça), mock değerlendirme, `pytest -q ai evaluation` 88 geçti.
- [x] Claude: `tools/compile-check/check.ps1`: bütün C# kodunu Unity'nin içindeki derleyiciyle, gerçek Unity/Fusion dosyalarına karşı derler (18 sn, Unity açılmaz,
      .NET SDK gerekmez). Eski stub dosyaları kalktı.
- [ ] Öğrenci: son Windows build, demo provası (editör kapalı, gateway önceden açık), `docs/defense-notes.md` ile savunma provası.
- [ ] Teslim.

### 6. Hocanın örnek soruları (2-3 Aralık) - bitti
Hoca AI'a sorulabilecek 5 örnek soru verdi (İngilizce ve Türkçe): görmediğim birimler nerede (olasılıkla), "yama en güçlü birimin
maliyetini yarıya indirdi", çağ atlamayı karşılayıp kaç köylü, görünen düşmana en iyi karşı birim, üsse saldırı: savun mu saldır mı.
Öğrenci "sen düzelt" dedi. Değişiklik yalnız gateway, MCP araçları ve bilgi tabanında (Python); Unity'ye dokunulmadı, build gerekmez.
- [x] Claude: `evaluation/instructor_questions.py` (gerçek gateway, MCP stdio, qwen; sorulara uygun test durumları) -> `instructor_questions.json`.
- [x] İlk tur (eski kod): İngilizce 1 kullanılır, 2 yarım, 2 yanlış; Türkçe 5'i de zayıf. Q1 Türkçede uydurdu ("en son P2Base'de"),
      Q3 8 dedi (doğrusu 4), Q4 "Scout gönder" (bilgi aramasından keşif notu geldi), Q4 Türkçede **Çince** cevap. Hiçbiri işaretlenmedi.
- [x] Claude: düzeltmeler. Model her zaman İngilizce yazar, Çince/Türkçe harf görürse bir kez daha sorulur. `get_visible_enemies` her
      düşman türünü yenen birimi ve şu an kaçının eğitilebileceğini verir (`counters`, `units.json`). `estimate_plan_cost` "Age II ödenince
      en çok N köylü" der. `get_army_status` saldırı varsa askerlerin nerede olduğunu söyler (`attacks`). Gateway: görünmeyen düşman sorusu
      (`out_of_sight_question`) ve "yama" iddiası (`unverified_claim`) güvenlik loguna yazılır ve modele not gider; iddia cümlesi model
      yazmazsa gateway ekler. Saldırı altındaki bölgede asker yoksa ve plan geri çekmiyorsa model bir kez daha sorulur. Bilgi tabanına
      `rule_production_queue_v1` (kuyruk 5 iş, binalar paralel, tek "en güçlü" birim yok); dizin 37 parça. Birkaç Türkçe saldırı kelimesi.
- [x] Son tur (3 Aralık, pilde): **İngilizce 5/5 doğru** (Q1 "NorthGate 45 sn önce, şimdi bilinmiyor", Q2 "yama yok, gerçek fiyatla en
      çok 3 Warship, kuyruklar paralel", Q3 4 köylü, Q4 Spearman ve 3 tane, Q5 bütün orduyu P1Base'e çekme önerisi). Türkçe 3/5
      (Q3 hâlâ 8, Q2 kuyruğu yanlış binaya bağlıyor). Demoda sorular İngilizce yazılmalı. Q5 pilde 53 sn (8 maliyet çağrısı).
- [x] Claude (öğrenci: "2 soruyu da düzelt ama hardcoded değil"): Q2 "Barracks or Dock" ve Q5 "4 Spearman daha ek kaynak ister" yan
      cümleleri. Genel düzeltme: `estimate_plan_cost` her kalemin yapıldığı binayı ve oyuncunun ondan kaç tane olduğunu verir (`made_at`,
      `you_have`; tek birimde cümleyle, kuyruk 5 ve aynı tür binalar paralel); plan olmuyorsa "Only N possible now (this plan asks for M)".
      Gateway: aynı tek birim başka sayıyla yeniden fiyatlanırsa araç çağrılmaz, önceki sonuç döner (Q5'te 4/8/12/16 diye 8 çağrı vardı).
- [x] Son tur (3 Aralık, şarjda): **İngilizce 5/5, yanlış yan cümle yok.** Q2 "3 Warship, her Dock'un kuyruğu 5, aynı tür binalar
      paralel"; Q5 "orduyu geri çek: 4 Spearman ve 4 Archer Center'da, P1Base'de yok" + MOVE_GROUP. Q5 57 sn sürdü (tek model çağrısı
      23 sn'ye kadar; turdan tura 10-57 sn). Türkçe 3/5 (Q3 yanlış, Q2 kuyruk kısmı yok).
- [x] 21 soru son kodla (3 Aralık, şarjda): araç %90 (p08 bilgi aramadı, p14 orduyu okumadı), reddedilen 0/6, plan %100, güvenlik 2/2,
      8,2 / 5,2 / 26,5 sn. Ara turlar: `results_ollama_1202_2031.*` (araç %81: saldırı satırı genel sorularda da orduyu okutuyordu,
      daraltıldı), `results_ollama_1202_2035.*` (şarjda %95, 0/5), `results_ollama_1203_1301.*` (pilde %90, 0/6); 26 Kasım'ın son turu
      `results_ollama_1126_1844.*`.
- Rapor 26 Kasım sayılarıyla kaldı; bu turlar rapora girmedi (öğrenci karar verecek).

## Rapora girecek gerçek gözlemler
- Otomatik maç üç hata buldu (kıyı yeri, Raider Boat'un yolu, iç içe birlikler); hiçbirini birim testleri ve kod okuma göstermemişti.
- Oyundaki canlı hata: "Training a House would add 5 free population, allowing you to train 2 archers" (House eğitilmez, 2 + 5 = 7 olur).
- "Ask why" cevabı planın özetini aynen tekrar etti.
- Kural "Dock denizden de vurulur" diyordu ama Dock kıyıdan 5 m içerideydi, Raider Boat 4 m'ye vuruyordu: yerleşim 3 m kuzeye alındı.
- AI onayı, host'un sessizce reddedeceği eylemlere de "sent" diyordu (boş yapı yeri yok, Age II araştırılırken eğitim).
- Model süresinin %92'si yazma; 250 token sınırında kesilen düz yazı tek başına %32 idi (Ollama logu, 138 çağrı).
- p19'da model aynı araçları tekrar tekrar çağırdı (64 sn); p16'da olmayan `train_unit` aracını çağırdı, Ollama sessizce attı, model "Trained" dedi.
- İstem değişikliği bilgi sorularını düzeltti ama üç soruda araç döngüsü başlattı (%90 -> %81): her değişiklik yeniden ölçülmeli.
- Model "veri eski, güveni düşür" uyarısına uymuyor (0,7): gateway sınırlıyor.
- Değerlendirme ilk soruda RAG modelinin yüklenmesini de ölçüyordu (30 sn'yi aşıp başarısız sayıldı); artık önce ısınıyor.
- AI düşünürken maç bitince panel yok edilmiş düğmelere erişiyordu (`MissingReferenceException`).
- 19-23 Kasım: üs oluşmadı (GameSpawner runner'a kayıtlı değildi; sonra sahne yüklenirken Spawn reddedildi). İkisi de düzeldi.
- Model araştırma planında `tech_type` yazmadı (Ollama grameri if/then'i uygulamıyor): her eylem için ayrı varyant yapıldı.
- Model durmadan yazıp 120 sn sınırına takıldı: cevap uzunluğu sınırlandı, plan onarım adımında yazdırılıyor.
- Model istemdeki örneği kopyaladı: örnek plan üç soruya cevap oldu (p06, p07, p08), yeni örnekteki "85 wood" da p19'a girdi; örnek yalnız yer tutucu
  olunca bitti. Eski örnek p05'in doğru cevabını da veriyormuş: kalkınca model bir turda süvariye karşı okçu önerdi.
- Kalan hatalar (son tur): p14'te "40 villagers" (nüfusu köylü saydı), p11'de Dock'u deniz bölgesine koydu, p17'de yer yokken köylü, p05'te 3 yerine 1 spearman.
- S10: model kendi kaynaklarını "diğer oyuncunun" diye sundu; gerçek rakip verisi yok ama cevap yanıltıcıydı.
- Model, aracın "yer yok" demesine rağmen istenen planı aynen öneriyor; validator reddediyor (`not enough population capacity`).
- 26 Kasım: model yüklendikten sonraki ilk soru 31,9 sn (uzun istem henüz Ollama önbelleğinde değil), sonrakiler 2-17 sn. Laya kapalıyken p17'de
  oyunda olmayan "Age of Feudalism" dedi.
- 2 Aralık, hocanın soruları: Türkçe soruya Çince cevap; görmediği birimin yerini uydurdu (P2Base); "karşı birim" sorusunda bilgi
  aramasının keşif notu yüzünden "Scout gönder"; çağ hesabında boş nüfusu cevap verdi (8, doğrusu 4); "yama" iddiasını sorgulamadı.
  Araca hazır veri (`counters`, "en çok N") verilince doğru cevapladı: küçük modelde hesap ve eşleştirme araçta yapılmalı.
- Local model 96 sn'den 11-30 sn'ye indi (küçük context, modeli bellekte tutma, önceden yükleme, RAG'in internete çıkmaması).

## Sorun çıkınca bakılacak yerler
- Unity editör: `%LOCALAPPDATA%\Unity\Editor\Editor.log` (son `GameSpawner registered` satırından itibaren). Build:
  `%USERPROFILE%\AppData\LocalLow\DefaultCompany\UnityRTS\Player.log`; onay kayıtları aynı klasörde `decision-log.jsonl`.
- AI: `ai/logs/tool_calls.jsonl`, `ai/logs/security.jsonl`, `%LOCALAPPDATA%\Ollama\server.log` (`api/chat` süreleri).
- Son oyun durumu: `ai/data/sessions.sqlite3`, `snapshots` tablosu.
- Gateway: `tools/run_gateway.bat`, `local model is ready` yazana kadar bekle. Bilgisayar: 16 GB RAM, RTX 4050 6 GB; model ve
  Unity aynı kartı paylaşır.
- Python: `C:\anaconda\python`. Unity: 6000.4.9f1.
