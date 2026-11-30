# Tema 4: Matkassen

Gruppen gör endast detta tema. Gemensamma krav står i `inlämningsuppgift.md`.

## **Kund**

En kund är en prenumerant.

- `customer_id`: `str`
- `name`: `str`
- `city`: `str`
- `weeks_subscribed`: `int`
- `skipped_weeks`: `int`
- `weekly_price`: `float`, kronor per levererad kasse

```csv
customer_id,name,city,weeks_subscribed,skipped_weeks,weekly_price
K001,Hanna Ek,Örebro,3,0,649
```

Minst 12 giltiga prenumeranter, minst en i varje segment, och minst en ogiltig rad.

## **Segment**

Exakt dessa tre, plus Övriga sist. Alla fyra ärver från basklassen `Segment`. Första träff. Gränserna är inklusive. Exakt 4 veckor är ny prenumerant.

| Ordning | Segment | Subklass till `Segment` | Regel | Kampanj |
| --- | --- | --- | --- | --- |
| 1 | Ny prenumerant | `NewSubscriber` | `weeks_subscribed <= 4` | Välkomstmejl |
| 2 | Flitig pausare | `FrequentSkipper` | minst 8 veckor och `skipped_weeks * 2 >= weeks_subscribed` | Förslag på mindre kasse |
| 3 | Trogen prenumerant | `FaithfulSubscriber` | `weeks_subscribed >= 26` och `skipped_weeks <= 4` | Tack-erbjudande |
| 4 | Övriga | `OtherSubscriber` | Alla som blir kvar | Ingen kampanj |

## **Kampanjlista**

En rad per prenumerant. Minst kundnummer, namn, antal veckor och antal överhoppade veckor. Listan ska gå att skriva för vilket segment som helst.

## **Ogiltig data**

- Tomt namn eller tomt kundnummer.
- Fler överhoppade veckor än prenumererade veckor.
- Negativt antal veckor.
- Pris som är noll, negativt eller inte ett tal.
