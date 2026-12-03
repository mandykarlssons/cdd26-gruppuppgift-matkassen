# Innehåller basklassen Segment och de fyra segmentklasserna.
# 1: Klass: Ny prenumerant, Subklass: NewSubscriber Villkor: weeks_subscribed <= 4, Kampanj: Välkomstmejl
# 2: Klass: Flitig pausare, Subklass: FrequentSkipper Villkor: minst 8 veckor och skipped_weeks * 2 >= weeks_subscribed, Kampanj: Förslag på mindre kasse
# 3: Klass: Trogen prenumerant, Subklass: FaithfulSubscriber Villkor: weeks_subscribed >= 26 och skipped_weeks <= 4, Kampanj: Tack-erbjudande
# 4: Klass Övriga, Subklass: OtherSubscriber, Villkor: Alla som blir kvar, Kampanj: Ingen kampanj

# Exakt 4 veckor räknas som ny prenumerant. Gränserna är inklusive. En kund får endast tillhöra ett segment. Första segmentet som matchar kunden gäller. Övriga ska alltid ligga sist.