# Count IP Addresses

Solución en Python al ejercicio "Count IP Addresses" (Codewars).

## Problema
Dadas dos direcciones IPv4, devolver la cantidad de direcciones entre ellas, incluyendo la primera y excluyendo la última.

## Solución
Cada IPv4 se convierte en un número entero, tomando cada octeto como un "dígito" en base 256:

La cantidad de direcciones entre dos IP es la diferencia entre sus valores numéricos.

## Cómo ejecutarlo
    python count_ip_addresses.py

## Pruebas
| Inicio    | Fin             | Resultado  |
|-----------|-----------------|------------|
| 10.0.0.0  | 10.0.0.50       | 50         |
| 10.0.0.0  | 10.0.1.0        | 256        |
| 20.0.0.10 | 20.0.1.0        | 246        |
| 0.0.0.0   | 255.255.255.255 | 4294967295 |
