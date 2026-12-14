<div align="center">

<a href="#readme">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/readme/hero-ru-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset=".github/readme/hero-ru-light.svg">
    <img alt="Unsub TV: один экран вместо семи подписок" src=".github/readme/hero-ru-dark.svg" width="100%">
  </picture>
</a>

**Русский** · [English](README.en.md)

<p align="center">
<a href="https://github.com/Startupingarage/unsub-tv-releases/releases"><img alt="Свежая версия, включая альфа-выпуски" src="https://img.shields.io/github/v/release/Startupingarage/unsub-tv-releases?include_prereleases&sort=date&style=for-the-badge&label=%D0%B2%D0%B5%D1%80%D1%81%D0%B8%D1%8F&color=92baff&labelColor=131d32"></a>
<a href="https://github.com/Startupingarage/unsub-tv-releases/releases"><img alt="Скачивания" src="https://img.shields.io/github/downloads/Startupingarage/unsub-tv-releases/total?style=for-the-badge&label=%D1%81%D0%BA%D0%B0%D1%87%D0%B8%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F&color=adc8f6&labelColor=131d32"></a>
<img alt="Android TV 8.0+" src="https://img.shields.io/badge/Android%20TV-8.0%2B-a6a8f4?style=for-the-badge&labelColor=131d32">
<img alt="Цена: бесплатно" src="https://img.shields.io/badge/%D1%86%D0%B5%D0%BD%D0%B0-0%20%E2%82%BD%20%D0%BD%D0%B0%D0%B2%D1%81%D0%B5%D0%B3%D0%B4%D0%B0-a2ceff?style=for-the-badge&labelColor=131d32">
</p>

<br><br>

<p align="center">
<a href="https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.3.16/UnsubTV-Companion-0.2.80.apk"><img alt="Скачать для телефона Android" src=".github/readme/btn-android-ru.svg" height="56"></a>&nbsp;
<a href="https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.3.16/UnsubTV-Setup-1.1.82.zip"><img alt="Скачать для ПК с Windows" src=".github/readme/btn-windows-ru.svg" height="56"></a>&nbsp;
<a href="https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.3.16/UnsubTV-3.3.16-196.apk"><img alt="Скачать TV APK" src=".github/readme/btn-tv-ru.svg" height="56"></a>
</p>

<sub><a href="https://github.com/Startupingarage/unsub-tv-releases/releases/tag/v3.3.16"><b>3.3.16 · альфа</b></a> &nbsp;·&nbsp; <a href="https://github.com/Startupingarage/unsub-tv-releases/releases/latest">Стабильный выпуск</a></sub>

<br>

[**🚀 Быстрый старт (установка)**](#быстрый-старт) &nbsp;·&nbsp; [**Зачем**](#зачем) &nbsp;·&nbsp; [**Возможности**](#возможности) &nbsp;·&nbsp; [**Пульт**](#пульт) &nbsp;·&nbsp; [**Как устроено**](#как-устроено) &nbsp;·&nbsp; [**Вопросы**](#вопросы) &nbsp;·&nbsp; [**Приватность**](#приватность)

<br>

<img alt="Unsub TV на телевизоре: главная, фильм в фокусе, карточка фильма, мои списки, результаты голосового поиска, нижние ряды" src=".github/readme/tour-ru.svg" width="100%">

</div>

<img src=".github/readme/divider.svg" width="100%" alt="">

## Быстрый старт

> [!IMPORTANT]
> В **[свежем выпуске][release]** выбери один установщик под свое устройство. Для установки с телефона или ПК подключи оба устройства к одной домашней сети.

### Что скачать

| Устройство | Файл в Releases | Что это |
| :-- | :-- | :-- |
| 📱 **Телефон Android** | [Companion APK][android] | **Основной способ.** Ставит Unsub TV на телевизор, обновляет его и работает как пульт. |
| 💻 **Компьютер с Windows** | [Setup ZIP][windows] | Устанавливает и обновляет приложения с ПК. |
| 📺 **Сам телевизор** | [TV APK][tv] | Только Unsub TV для ручной установки или обновления. |
| 🔐 **Проверка файлов** | [SHA256SUMS.txt][checksums] | Сверь SHA-256 скачанного файла перед установкой. |

> [!TIP]
> В Companion и Setup уже есть Unsub TV, Решала ТВ и Unsub YouTube. Скачивать TV APK отдельно не нужно.

### Шаг 1. Одна сеть

Подключи телефон или ПК и телевизор **к одному домашнему роутеру**. Гостевая сеть и «изоляция устройств» в роутере мешают подключению. VPN на телефоне или ПК тоже иногда блокирует локальную сеть, тогда на время установки его лучше выключить.

### Шаг 2. Поставь установщик

<details open>
<summary><b>📱 С телефона Android</b> &nbsp;<sub>основной способ</sub></summary>
<br>

1. Скачай [Companion APK][android] прямо на телефон.
2. Открой файл. Если Android спросит разрешение на установку, разреши его только тому приложению, через которое открыл APK (браузер или «Файлы»).
3. Запусти **Unsub TV Companion** и выбери **«Установить на новый ТВ»**.

</details>

<details>
<summary><b>💻 С компьютера Windows</b></summary>
<br>

1. Скачай [Setup ZIP][windows] на компьютер.
2. Распакуй архив **полностью** и открой распакованную папку.
3. Запусти `UnsubTV-Setup.exe` и выбери **«Новая установка»**. Если Windows предупредит о неизвестном издателе, сначала сверь контрольную сумму из `SHA256SUMS.txt`.

</details>

### Шаг 3. Подключи телевизор

1. Открой на телевизоре **Настройки → Система → Об устройстве**. Нажми на номер сборки семь раз. Вернись в **Система → Для разработчиков**, включи **Отладку по Wi-Fi** и разреши ее для домашней сети.
2. Выбери телевизор в мастере. Сверь модель и адрес. **Порт подключения** указан на основной странице отладки.
3. Если мастер просит код, открой на ТВ **Создать сопряжение по коду**. Введи **порт сопряжения и шестизначный код из этого окна**. Оставь его открытым до подтверждения. Если устройства уже сопряжены, хватит адреса подключения.

<details>
<summary><b>Где искать два порта на экране ТВ</b></summary>
<br>

Введи значения со своего телевизора. После перезагрузки порт может измениться.

![Порт подключения и порт сопряжения](.github/readme/studio/ports-ru.svg)

</details>

> [!IMPORTANT]
> **Забывай сеть Wi-Fi только по запросу мастера при смене главного экрана.** Сначала убедись, что помнишь пароль. Если мастер просто не видит телевизор, оставь сеть как есть.

<details>
<summary><b>Мастер попросил забыть сеть. Зачем и как вернуть связь?</b></summary>
<br>

На некоторых ТВ Android может удалить сеть первого запуска при смене главного экрана. Мастер приостанавливает этот шаг, чтобы ты мог заново сохранить сеть. Простое отключение Wi-Fi оставляет старую запись.

1. Если забыл пароль, остановись. Установленные приложения останутся на ТВ.
2. Оставь телефон в домашней сети. На ТВ открой **Настройки → Сеть и Интернет**, выбери сеть первого запуска и нажми **Забыть сеть**. Связь с мастером прервется.
3. С пульта подключи ТВ к домашнему Wi-Fi заново. В настройках Unsub TV снова выбери его главным экраном.
4. Открой **Отладку по Wi-Fi**. В Companion нажми **ТВ снова в сети → Найти ТВ заново**. Сверь модель ТВ и новый адрес.

</details>

### Шаг 4. Готово

Выбери приложения и подтверди запросы на ТВ. Дождись результата по каждому приложению. Выбери Unsub TV главным экраном и нажми <kbd>Home</kbd> на пульте. 🍿

Для личных рекомендаций войди в свой профиль Unsub YouTube. Если запускаешь Решалу ТВ без переноса данных, выбери **Не нужно, начать заново**. Groq и VPN можно настроить позже.

<details>
<summary><b>🔄 Как обновиться</b></summary>
<br>

На телевизоре открой **колокольчик → Проверить** и подтверди установку. Списки и настройки сохранятся. Изменения можно посмотреть в **Настройки → Система → О программе → Что нового**.

Для обновления с телефона или ПК скачай [Companion][android] или [Setup][windows] и выбери **Обновить Unsub TV**. Если нужны только стабильные версии, выбери стабильный канал в меню **⋮** Companion или сними флажок **Включать тестовые выпуски** в Setup. [Стабильный выпуск][stable] и [его контрольные суммы][sums] доступны отдельно.

</details>

<details>
<summary><b>🧯 Не подключается?</b></summary>
<br>

- Проверь, что оба устройства в одной домашней сети. ТВ можно подключить к роутеру кабелем.
- Выключи VPN на телефоне или ПК и на ТВ на время подключения.
- После перезагрузки ТВ порт отладки может смениться. Обнови поиск в мастере или введи текущий адрес с экрана отладки.
- Если устройства уже сопряжены, код вводить заново не нужно. Хватит адреса подключения.

</details>

**Для установки подойдут** Android TV и Google TV с Android 8.0 или новее (API 26). Для Companion тоже нужен Android 8.0 или новее. Возможность заменить главный экран зависит от прошивки.

<img src=".github/readme/divider.svg" width="100%" alt="">

## Зачем

Платишь за пять–семь сервисов, а вечером скачешь между пятью–семью приложениями в поисках одного фильма. А после работы хочется просто сесть и нажать «плей».

**Unsub TV — один главный экран для всего этого.** Рекомендации YouTube, фильмы, твои приложения и твои списки на одном экране, и все это управляется обычным пультом. Без аккаунта Unsub, без рекламы, без подписки. Проект живет на донатах.

<img src=".github/readme/divider.svg" width="100%" alt="">

## Возможности

<table>
  <tr>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/ru/home.jpg" alt="Главный экран">
      <h3>🏠 Один главный экран</h3>
      Рекомендации YouTube и фильмы рядом с любимыми приложениями. Фокус светится — видно с дивана.
    </td>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/ru/voice-results.jpg" alt="Результаты голосового поиска">
      <h3>🎙️ Просто скажи</h3>
      Нажми микрофон и назови фильм. С ключом Groq можно искать по описанию. Попробуй сказать <i>«старая фантастика»</i>.
    </td>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/ru/lists.jpg" alt="Мои списки">
      <h3>🔖 Мои списки</h3>
      «На потом», «Продолжить», «Просмотрено» и «Не предлагать». Все хранится на телевизоре.
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/ru/movie.jpg" alt="Действия с фильмом">
      <h3>⚡ Все в один клик</h3>
      Смотреть, отложить, отметить просмотренным, скрыть, найти похожее. Удерживай <kbd>OK</kbd> на любой карточке.
    </td>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/ru/companion.jpg" alt="Android Companion">
      <h3>📱 Телефон вместо пульта</h3>
      Companion ставит и обновляет приложение на ТВ, набирает запросы за тебя и открывает списки. На главном экране Companion можно сменить ключ Groq.
    </td>
    <td width="33%" valign="top">
      <img src=".github/readme/shots/ru/settings.jpg" alt="Настройки">
      <h3>🛠️ Настрой под себя</h3>
      Главный экран, поиск, экран и звук, пульт и таймер сна. Русский и английский из коробки.
    </td>
  </tr>
</table>

<details>
<summary><b>Карточки фильмов и стекло на «Ультре»</b></summary>
<br>

На главном экране выдели **Открыть карточку**. В поиске и «Моих списках» удерживай <kbd>OK</kbd>. Unsub TV начнет читать постер из кеша. Если картинки на ТВ еще нет, она загрузится из сети при открытии карточки.

На «Ультре» приложение заранее готовит стекло панели и кнопок. В окнах обновления и «Что нового» размытое изображение главного экрана преломляется до краев панели. [Подробнее в заметках к 3.3.16](https://github.com/Startupingarage/unsub-tv-releases/releases/tag/v3.3.16).

</details>

<details>
<summary><b>Заставка и десять цветовых тем</b></summary>
<br>

При смене цифр по рельефу расходятся волны света. Открой **Настройки → Экран и звук → Цвет оформления** и выбери одну из десяти палитр. Чтобы увидеть ее сразу, открой **Предпросмотр заставки**.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset=".github/readme/shots/ru/screensaver.jpg">
  <img src=".github/readme/anim/screensaver-ru.webp" width="100%" alt="Стеклянные часы и световые волны на рельефе заставки">
</picture>

**Эффекты стекла** и **Качество заставки** настраиваются отдельно. Начни с **Авто**. На слабой приставке попробуй **Легкие**, на более мощной — **Полные** или **Ультра**. Для преломления стекла на «Ультре» нужны Android 13 или новее и аппаратная отрисовка. Вместо рельефа можно выбрать фотографии.

</details>

<details>
<summary><b>TikTok и VPN</b></summary>
<br>

Открой **Все приложения → TikTok** или скажи «Открой TikTok». Встроенный просмотр в альфе использует маршрут Unsub TV через Amnezia. Понадобятся Android System WebView, сетевая отладка и подтвержденный маршрут. Если связь с VPN пропадет, страница закроется.

Переключай ролики стрелками вверх и вниз. <kbd>OK</kbd> ставит на паузу, <kbd>Меню</kbd> открывает вход по QR-коду. Сайт может запросить авторизацию или дату рождения.

- **Новый профиль.** Выбери приложения до импорта профиля. Оба мастера добавят обнаруженные TikTok, Instagram, YouTube и Unsub TV в список «Через VPN». Решала ТВ подключается напрямую.
- **Существующий профиль.** Мастер сохранит его. Добавь недостающие приложения в раздельном туннелировании Amnezia, переподключи VPN и повтори проверку в разделе **VPN и сервер**.
- **Отдельные приложения.** На Android TV 11 и новее можно установить OpenTikTok. Его маршрут проверяется отдельно. Для Instagram TV мастер открывает Google Play на ТВ. Если приложение доступно, установи его и вернись к проверке. Этот шаг можно пропустить.

</details>

<details>
<summary><b>Что еще умеет</b></summary>
<br>

- **Подбор по описанию.** Добавь свой ключ Groq и попроси «космическую фантастику 70-х». Поиск по названию работает и без ключа.
- **Набор с телефона.** Отсканируй QR на телевизоре и отправь текст с телефона вместо набора стрелками.
- **Обновления с пульта.** Открой колокольчик и нажми «Проверить». Настройки, списки и ключи останутся на месте.
- **Легкий путь назад.** Один переключатель в настройках возвращает родной главный экран телевизора.
- **Бережет старые приставки.** Статичный фон, ограниченные загрузки и без увеличения фокуса при малом объеме памяти.
- **Работает сам.** После настройки телевизору не нужны ни телефон, ни постоянно включенный ПК.

</details>

<img src=".github/readme/divider.svg" width="100%" alt="">

## Пульт

| Кнопка | Что происходит |
| :-- | :-- |
| <kbd>🎤</kbd> | Голосовой поиск |
| <kbd>OK</kbd> | Выбрать выделенный пункт |
| <kbd>OK</kbd> *удерживать* | Открыть меню рекомендации, перейти в карточку, отложить фильм или найти похожее |
| <kbd>▼</kbd> | Вниз — «Продолжить просмотр» и «На потом» |
| <kbd>Меню</kbd> | Обновить рекомендации на главном экране |
| <kbd>Home</kbd> | Назад в Unsub TV |

<img src=".github/readme/divider.svg" width="100%" alt="">

## Как устроено

```mermaid
flowchart LR
    phone["📱 Companion<br/>телефон Android"] -- "установка · обновление · пульт" --> tv
    pc["💻 Windows Setup"] -- "установка · обновление" --> tv
    tv(["📺 Unsub TV<br/>твой главный экран"])
    yt["▶️ YouTube"] -- "твои рекомендации" --> tv
    films["🎬 Каталог фильмов"] -- "поиск · постеры" --> tv
    rel[("GitHub Releases")] -. "новые версии" .-> phone
    rel -. "новые версии" .-> pc
    rel -. "обновления с пульта" .-> tv
```

<img src=".github/readme/divider.svg" width="100%" alt="">

## Вопросы

<details>
<summary><b>Это правда бесплатно?</b></summary>
<br>
Да. Ни подписки, ни рекламы, ни платной версии. Проект живет только на донатах.
</details>

<details>
<summary><b>Я не потеряю родной экран телевизора?</b></summary>
<br>
Нет. <b>Настройки → Главный экран → Главная страница → Штатный режим</b> возвращает его. Чтобы вернуться обратно, открой Unsub TV из списка приложений и переключи назад. Приложения и аккаунты остаются на месте.
</details>

<details>
<summary><b>Телефон или ПК должны быть все время включены?</b></summary>
<br>
Нет. Они нужны для установки и обновлений. Дальше телевизор работает сам.
</details>

<details>
<summary><b>Нужен ли ключ Groq и где его поменять?</b></summary>
<br>

Нет. Поиск по названию работает без него. Для подбора по описанию открой **Ключ Groq** на главном экране Companion. [Создай отдельный ключ для Unsub TV](https://console.groq.com/keys) кнопкой **Create API Key**. Вставь его целиком и дождись проверки. Заменить ключ можно там же. Ключ TMDB и код Amnezia для этого не подходят.

</details>

<details>
<summary><b>Какие устройства поддерживаются?</b></summary>
<br>
Приставки и телевизоры на Android TV и Google TV с Android 8.0 или новее. Основное тестовое устройство — Xiaomi TV Box S (3-го поколения) с Android 14.
</details>

<img src=".github/readme/divider.svg" width="100%" alt="">

## Планы

- [x] Русский и английский в приложении для ТВ, Android Companion и Windows Setup
- [x] Установка и обновление с телефона или ПК
- [x] Голосовой поиск и подбор по описанию
- [x] Мои списки — на потом, продолжить, просмотрено, не предлагать
- [x] Новый главный экран с большой карточкой
- [x] Обновления из колокольчика и история изменений на телевизоре
- [x] Стеклянные часы, десять палитр и отдельная настройка качества заставки

<img src=".github/readme/divider.svg" width="100%" alt="">

## Приватность

Unsub TV хранит настройки, списки, недавно открытые материалы и кеш рекомендаций на телевизоре. Если добавить ключ Groq, приложение зашифрует его через Android Keystore и будет отправлять текст запроса в Groq только при подборе по описанию. Голосовой ввод работает через системное распознавание речи телевизора.

## Поддержать

Unsub TV бесплатный и таким останется. Если он сэкономил тебе пару подписок — поставь ⭐ репозиторию и расскажи другу.

## Лицензия и благодарности

Unsub TV распространяется по закрытой лицензии. Все права защищены. Сторонние компоненты сохраняют свои лицензии.

Экраны тура и заставка сняты на эмуляторе Android TV в тестовой сборке Unsub TV 3.3.16 с демонстрационными данными. Фотографии с Wikimedia Commons предоставили Kevin M. Gill, Jakub Hałun (CC BY 4.0), Michal Klajban, Giles Laurent, Gerda Arendt (CC BY-SA 4.0), Sonse (CC BY 2.0), NASA (общественное достояние). Постеры фильмов в туре — общественное достояние.

Фон заставки основан на компоненте Topography из [React Bits](https://github.com/DavidHDev/react-bits) David Haz (MIT + Commons Clause, [лицензия](https://github.com/DavidHDev/react-bits/blob/main/LICENSE.md)).

Скриншоты и записи сделаны на эмуляторах Android TV и телефона с демонстрационными данными. Постеры и кадры в витрине взяты из открытых фильмов Blender — Sintel, Big Buck Bunny, Tears of Steel (CC BY 3.0, Blender Foundation), Cosmos Laundromat (CC BY 4.0, Blender Institute), Sprite Fright (CC BY 4.0, Blender Studio), Elephants Dream (CC BY 2.5, Orange Open Movie Project). Названия роликов YouTube в витрине вымышлены. Фото с Wikimedia Commons — Kevin M. Gill (CC BY 4.0), Giles Laurent (CC BY-SA 4.0).

<div align="center">
<br>
<img src=".github/readme/divider.svg" width="60%" alt="">
<br>
<sub>Сделано для вечеров на диване · <a href="#readme">наверх ↑</a></sub>
</div>

[release]: https://github.com/Startupingarage/unsub-tv-releases/releases/tag/v3.3.16
[android]: https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.3.16/UnsubTV-Companion-0.2.80.apk
[windows]: https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.3.16/UnsubTV-Setup-1.1.82.zip
[tv]: https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.3.16/UnsubTV-3.3.16-196.apk
[checksums]: https://github.com/Startupingarage/unsub-tv-releases/releases/download/v3.3.16/SHA256SUMS.txt
[stable]: https://github.com/Startupingarage/unsub-tv-releases/releases/latest
[sums]: https://github.com/Startupingarage/unsub-tv-releases/releases/latest/download/SHA256SUMS.txt
