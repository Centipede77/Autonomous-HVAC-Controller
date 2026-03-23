# Fuzzy Logic Rules

У системі використано набір правил нечіткої логіки для керування HVAC.

## Input variables
- Indoor temperature
- Outdoor temperature
- Occupancy

## Output variables
- HVAC mode
- Setpoint temperature

## Example rules
1. IF indoor temperature is LOW AND occupancy is HIGH THEN mode = HEATING
2. IF indoor temperature is HIGH AND occupancy is HIGH THEN mode = COOLING
3. IF indoor temperature is COMFORTABLE AND outdoor temperature is MILD THEN mode = VENTILATION
4. IF occupancy is LOW THEN mode = IDLE