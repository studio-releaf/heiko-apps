# heiko-apps

AppHub uygulamasının okuduğu sürüm listesi: `versions.json`.

AppHub bu adresi okur:
`https://raw.githubusercontent.com/studio-releaf/heiko-apps/main/versions.json`

> Bu depo herkese açıktır. Şifre, anahtar ya da kişisel bilgi koyma.

## Yeni sürüm çıkınca

1. Önce APK'yı indirme klasörüne yükle (Play uygulamasında: yeni sürüm üretimde yayında olsun). Liste önce güncellenirse kullanıcı henüz olmayan bir güncelleme görür.
2. `versions.json` içinde uygulamanın satırında `versionName` ve `versionCode` değerlerini değiştir.
   - `versionCode` **APK'nın içinden** okunur, pubspec'ten değil: `aapt dump badging <apk>`.
     `flutter build apk --split-per-abi` arm64 için 2000 ekler (`1.0.1+2` → `2002`).
   - Play uygulamasında AAB'nin kodu yazılır, 2000 eklenmez (`2.0.1+25` → `25`).
   - Karşılaştırma yalnızca `versionCode` ile yapılır, o yüzden her sürümde artmalı.
3. `updated` tarihini değiştir (`YYYY-AA-GG`).
4. Denetle, commit + push:
   ```
   python kontrol.py
   git add versions.json
   git commit -m "Abgehakt 1.5.1"
   git push
   ```
5. GitHub adresi yaklaşık 5 dakika önbellekte tutar; sonra AppHub'da görünür.

## Yeni uygulama

`apps` içine bir satır ekle. AppHub'ı güncellemek gerekmez.

| Alan | Anlamı |
|---|---|
| `package` | `applicationId`, `com.ataseversoftware.` ile başlar |
| `name` | Telefonda görünen ad |
| `versionName` | Gösterilen sürüm |
| `versionCode` | Karşılaştırılan sayı |
| `description` | Kısa Almanca açıklama („Nicht installiert“ bölümünde) |
| `source` | `drive` → `downloadFolder` açılır, `play` → Play Store sayfası |

## `format`

Şu an `1`. Yalnızca eski AppHub'ın okuyamayacağı bir yapı değişikliğinde artırılır; eski AppHub o zaman „Bitte AppHub aktualisieren.“ der. Yeni, isteğe bağlı alan eklemek için artırma.
