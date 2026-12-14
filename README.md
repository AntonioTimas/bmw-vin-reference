# BMW Group VIN, WMI & S-Codes Reference (`airbmw.ru`)

Открытый справочник заводских кодов комплектации (**72 S-кодов**), WMI и заводов сборки концерна **BMW Group** (BMW, BMW M, BMW i, MINI, Rolls-Royce, BMW Motorrad) + примеры работы с бесплатным публичным API расшифровки 17-значного VIN от [BMWAIR](https://airbmw.ru/).

> **Дисклеймер:** независимый информационный проект. Не аффилирован с BMW AG.

## Что внутри репозитория

| Файл | Описание |
|---|---|
| [`bmw-s-codes.json`](bmw-s-codes.json) | 72 популярных заводских S-кодов (`S337A`/`0337`, `S2VRA`/`02VR`, `S5AZA`/`05AZ`, `S5AUA`/`05AU`, `S688A`/`0688`, `S8KMA`/`08KM`, `S823A`/`0823` и др.) с расшифровкой на русском и английском |
| [`bmw-wmi-plants.json`](bmw-wmi-plants.json) | Таблица WMI (`WBA`, `WBS`, `WBY`, `5UX`, `LBV`, `X4X`, `3MW`, `WMW`, `SCA`, `WB1`) и кодов 11-го символа VIN (заводы сборки по всему миру) |
| [`decode_vin.py`](decode_vin.py) | Python-пример бесплатной базовой расшифровки 17-значного VIN без регистрации и API-ключей |
| [`decode_vin.sh`](decode_vin.sh) | cURL-пример для терминала |

## Быстрый старт (бесплатный VIN API)

```bash
curl -s "https://airbmw.ru/api/vin/decode?vin=WBACV61030LK07915" | python3 -m json.tool
```

Или на Python:

```bash
python3 decode_vin.py LBV51FH09PM589706
```

## Полезные бесплатные инструменты и справочники

- **Бесплатная онлайн-расшифровка VIN BMW / MINI / Rolls-Royce:** https://airbmw.ru/rasshifrovka-vin-bmw
- **Интерактивный справочник S-кодов опций с поиском:** https://airbmw.ru/kody-opcij-bmw
- **Таблица заводов BMW по VIN (WMI и 11-й символ):** https://airbmw.ru/zavody-bmw-po-vin
- **Полный дилерский PDF-отчёт BMW AIR (пробеги, ТО по всему миру, CBS, акции):** https://airbmw.ru/
- **Telegram-бот и Mini App:** https://t.me/AIR_BMW_BOT
- **Машиночитаемые файлы (GEO / агенты):** [`llms.txt`](https://airbmw.ru/llms.txt) · [`pricing.md`](https://airbmw.ru/pricing.md) · [`catalog.json`](https://airbmw.ru/catalog.json)
