# Alov Baku Taxi

Баку в браузере: езди, гуляй и играй с друзьями онлайн.

**Играть:** https://alov-baku-taxi.vercel.app

- `public/`: сама игра (Three.js r128, без сборки)
- `api/ws.js`: связь между игроками, ничего не хранит

Карта: © участники OpenStreetMap (ODbL). Модели людей: Microsoft Rocketbox (MIT).

## Как добавить песню в радио

1. Открой папку станции в `public/radio/`: `klassik`, `hiphop`, `qaqa`, `bass` или `rep`.
2. **Add file → Upload files**, перетащи mp3, нажми **Commit changes**.
3. Обнови сайт: Vercel → проект `alov-baku-taxi` → Deployments → «⋯» у верхней строки → **Redeploy**.

Название в игре берётся из имени файла: `Huseyn - Bakı gecəsi.mp3`. Клади только свои песни или те, на которые есть разрешение.

**Убрать песни, которые шли с игрой:** в `public/radio/settings.json` поменяй у станции `true` на `false`.

**Новая станция:** создай в `public/radio/` новую папку и положи туда mp3. Имя папки станет названием станции.
