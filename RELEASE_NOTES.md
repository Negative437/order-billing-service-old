# Release Notes – order-billing-service

## v1.1.0 (порівняно з v1.0.0)

### Added
- Спеціальна базова ставка доставки **80.0** для міста **Kyiv** (Ivano-Frankivsk – 50.0, інші міста – 110.0).
- Явний параметр ставки податку `tax_rate` у функції `process_standard_invoice` (значення за замовчуванням – `0.20`).

### Changed
- Коефіцієнт доставки за вагу збільшено з **12.0** до **15.0** за кілограм.
- Модуль переведено на **Data Coupling**: функції отримують лише прості дані (сума, місто, вага, ставка податку) і не залежать від глобального стану.
- Логіку рахунків розділено на дві окремі функції: `process_standard_invoice(...)` та `process_tax_exempt_invoice(...)`.

### Breaking Changes
- Змінено сигнатуру `calculate_delivery_cost`: було `(customer: CustomerProfile, weight_kg)`, стало `(city: str, weight_kg: float)`.
- Видалено функцію `process_invoice(amount, customer, weight_kg, mode_flag)` разом із прапорцем `mode_flag`; замість неї використовуйте `process_standard_invoice(amount, city, weight_kg, tax_rate=0.20)` або `process_tax_exempt_invoice(amount, city, weight_kg)`.
- Видалено глобальну змінну `GLOBAL_TAX_RATE`; ставку податку потрібно передавати аргументом `tax_rate`.
