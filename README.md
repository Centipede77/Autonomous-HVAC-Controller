# Autonomous HVAC Controller

Цей проєкт реалізує **автономну HVAC систему** з використанням:

* multi-sensor fusion
* fuzzy logic control
* comfort optimization (PMV)
* energy minimization

Система працює **локально (без хмари)** та керується через OpenHAB.

---

## 1. HVAC System Architecture

```text
Sensors (Temperature, Occupancy, Weather, Energy)
            |
            v
     Sensor Fusion Layer
            |
            v
     Fuzzy Logic Controller
            |
            v
   Comfort Optimization (PMV)
            |
            v
    Energy Optimization Module
            |
            v
        HVAC System
            |
            v
      OpenHAB Dashboard
```

---

## 2. Multi-Sensor Fusion

Система об'єднує дані з кількох джерел:

* температурні датчики (кілька зон)
* датчики присутності (occupancy)
* погодні дані (симуляція)
* енергомоніторинг

### Метод:

Використовується **зважене середнє**:

```text
FusedTemperature = T1*0.4 + T2*0.3 + T3*0.3
```

Occupancy визначається як сума активних зон.

---

## 3. Fuzzy Logic Control

Для керування HVAC використовується **rule-based fuzzy логіка**.

### Вхідні параметри:

* indoor temperature
* outdoor temperature
* occupancy

### Вихід:

* режим HVAC (heating / cooling / ventilation / idle)
* setpoint температура

### Основні правила:

* IF temperature LOW AND occupancy HIGH → HEATING
* IF temperature HIGH AND occupancy HIGH → COOLING
* IF temperature NORMAL AND outdoor COOL → VENTILATION
* IF occupancy LOW → IDLE

### Defuzzification

У проєкті використано **спрощений підхід**:

* fuzzy оцінка → чітке рішення (crisp output)

---

## 4. Comfort Optimization (PMV)

Система оцінює комфорт через **PMV (Predicted Mean Vote)**.

### Формула (спрощена):

```text
PMV = (T - 22)*0.25 + (Humidity - 50)*0.01 + Occupancy*0.05
```

### Інтерпретація:

| PMV       | Статус        |
| --------- | ------------- |
| -0.5..0.5 | Comfortable   |
| 0.5..1    | Slightly warm |
| -1..-0.5  | Slightly cool |
| інше      | Uncomfortable |

### Comfort Score

* Comfortable → 95%
* Slight discomfort → 75%
* Uncomfortable → 50%

---

## 5. Energy Minimization

Система мінімізує енергоспоживання через:

### 1. Energy budget

* контроль денного бюджету енергії

### 2. Peak avoidance

* вимикає HVAC при перевищенні навантаження

### 3. Adaptive control

* зменшує інтенсивність при низькій occupancy

### 4. Smart режими

* ventilation замість heating/cooling

---

## 6. Optimization Method

Використовується **multi-objective optimization**:

Пріоритети:

1. Комфорт користувача
2. Енергоспоживання
3. Пікове навантаження

Система знаходить баланс між:

* комфортом (PMV)
* витратами енергії
* навантаженням системи

---

## 7. Energy Savings Analysis

Система дозволяє досягти економії за рахунок:

* sensor fusion (точніші рішення)
* occupancy-based control
* адаптивного setpoint
* уникнення пікових навантажень

### Очікувані результати:

* ↓ час роботи HVAC
* ↓ зайве нагрівання/охолодження
* ↓ пікове навантаження
* ↑ ефективність системи

---

## 8. OpenHAB Dashboard

Система має UI через sitemap:

### Sensor Fusion

* температури зон
* fused temperature
* occupancy
* погодні дані

### HVAC Control

* режим (mode)
* setpoint
* стани (heating/cooling/ventilation)

### Comfort Indicators

* PMV
* comfort status
* comfort score

### Energy Dashboard

* поточна потужність
* споживання
* бюджет
* статус оптимізації
* економія

---

## 9. Project Structure

```text
openhab/
  items/          # всі Items
  rules/          # логіка системи
  sitemaps/       # UI
  things/         # симуляція сенсорів
  persistence/    # історичні дані

docs/
  fuzzy-rules.md
  optimization-method.md
  energy-savings-analysis.md

scripts/
  simulate_weather.py
```

---

## 10. Key Components

### Sensor Fusion Logic

* об'єднання температур
* обчислення occupancy

### Fuzzy Controller Rules

* вибір режиму HVAC
* керування setpoint

### Optimization Algorithms

* PMV calculation
* energy control logic
* peak avoidance

### Dashboard Configuration

* OpenHAB sitemap
* monitoring індикатори

---

## 11. How to Run

### Запуск OpenHAB

* скопіювати конфіг у `/etc/openhab`

### Запуск симуляції погоди

```bash
python scripts/simulate_weather.py
```

---

## 12. Requirements Coverage

Multi-sensor fusion
Fuzzy logic control
Membership rules
Comfort optimization (PMV)
Energy minimization
Optimization algorithms
Local computation
Dashboard (sitemap)
Energy tracking

---

## 13. Conclusion

Проєкт демонструє **інтелектуальну HVAC систему**, яка:

* автоматично адаптується до умов
* враховує комфорт користувача
* мінімізує енергоспоживання
* працює повністю локально

Це приклад застосування:

* IoT
* нечіткої логіки
* оптимізації
* енергоменеджменту