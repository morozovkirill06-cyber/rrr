# Tap Test для iPhone 14
Полностью собственное минимальное SwiftUI-приложение. Одна кнопка «Тап» увеличивает счётчик. Интернет, permissions и сторонние библиотеки не нужны.
1. Создай отдельный GitHub-репозиторий и добавь содержимое этой папки (включая скрытую папку .github).
2. Actions → Build Tap Test IPA (автоматически при push в main, либо Run workflow).
3. После зелёной сборки скачай Artifacts → TapTest-IPA, распакуй TapTest-unsigned.ipa.
4. На Windows установи AltServer по официальной инструкции https://faq.altstore.io/altstore-classic/how-to-install-altstore-windows. Подключи iPhone и установи AltStore Classic.
5. В AltStore на iPhone открой My Apps → + → выбери IPA из «Файлов». Подпись бесплатного Apple ID обычно действует 7 дней. Apple ID вводи только в официальном AltServer/AltStore.
6. Запусти Tap Test и нажми кнопку: число должно увеличиваться на 1. 
Сборка подготовлена, но требуется реальный запуск Xcode на GitHub. Не переименовывай ZIP в IPA.
