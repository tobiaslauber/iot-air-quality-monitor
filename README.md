# IoT Data Collection
🇬🇧 This project measures and analyzes indoor air quality using multiple sensors.

🇩🇪 Dieses Projekt misst und analysiert die Luftqualität in meinem Zimmer mithilfe verschiedener Sensoren.

## Luftqualitätsanalyse
### Autor: Tobias Lauber
---
### Projektidee und Motivation <br>
In meinem Projekt ging es darum, die Arbeits- und Luftqualität in meinem Zimmer mithilfe von Sensoren aufzuzeichnen und zu analysieren. Der Anlass für diese Idee war, dass ich mich beim Lernen oft in mein Zimmer zurückziehe – meist mit geschlossener Tür. Ich vermutete, dass dadurch sowohl CO₂-Wert, Temperatur als auch Luftfeuchtigkeit stark ansteigen.

Aus diesem Grund habe ich meinen Fachexperten nach einem CO₂-Sensor gefragt.<br>

---
### Sensoren im Einsatz <br>
Der verwendete Sensor (CO₂-, Temperatur- und Feuchtesensor, __SCD30__) misst neben CO₂ auch Temperatur und Luftfeuchtigkeit. Zusätzlich nutze ich den Temperatur- und Feuchtigkeitssensor (DHT11) aus der zur Verfügung gestellten Sensorbox zur Kontrolle: So kann ich prüfen, ob die Temperatur- und Feuchtigkeitswerte des SCD30 plausibel sind. Wenn sich die Werte stark unterscheiden, ist vermutlich einer der beiden Sensoren ungenau oder beschädigt.

--- 
### Visuelle Rückmeldung durch LED <br>
Ein weiteres Feature ist eine rote LED (**Grove – Red LED**), die aufleuchtet, sobald die Temperatur (gemessen vom DHT11) mindestens 27 °C erreicht. So kann man visuell erkennen, wenn es im Raum wärmer wird.

--- 
### Bonus: Digitale Zeitanzeige <br>
Als Bonus habe ich ein digitales Display (**4-Digit Display, TM1637**) integriert, das die aktuelle Uhrzeit in New York anzeigt. Der Hintergrund: In einem früheren Projekt mit Professoren aus den USA mussten wir ständig die Zeitverschiebung nachrechnen. Mit meinem Projekt möchte ich zeigen, dass man solche Probleme elegant mit einem Aktor lösen kann.

--- 
### Hardware-Plattform <br>
Als Plattform nutze ich den **Feather nRF52840 Express** in Kombination mit dem **FeatherWing ESP32 AirLift** als Wi-Fi-Radio-Modul. Das Ganze ist auf ein **Grove Shield for Particle Mesh** gesteckt, das mit Grove-Kabeln die Sensoren und Aktoren verbindet.

--- 
### Software <br>
Für die Umsetzung verwende ich CircuitPython und den Mu-Editor.

---

# Systemübersicht: 

            +------------------------+
            |    Sensor-Ebene       |
            |------------------------|
            | - DHT11 (Temp, Humid)  |
            | - SCD30 (CO₂, Temp2,   |
            |   Humid2)              |
            +------------------------+
                      |
                      | gemessene Werte
                      v
            +------------------------+
            |    Mikrocontroller     |
            |------------------------|
            | Feather nRF52840       |
            | mit WiFi über ESP32    |
            |                        |
            | Anzeige: TM1637 Uhr    |
            | LED (ab 27 °C rot)     |
            +------------------------+
                      |
                      | HTTP-GET Request
                      | (alle 15 Sekunden)
                      v
            +------------------------+
            |   ThingSpeak Cloud     |
            |------------------------|
            |   Datenempfang:        |
            |   field1 = Humid       |
            |   field2 = Temp        |
            |   field3 = CO2         |
            |   field4 = Temp2       |
            |   field5 = Humid2      |
            +------------------------+

---

## Payload-Format Beispiel

`https://api.thingspeak.com/update?api_key=DEIN_API_KEY&field1=73&field2=27.6&field3=502.4&field4=27.2&field5=72.5`  
**Notiz:** Den API-Key muss man natürlich ersetzen.

---
### Feldbeschreibung

| Feld | Bedeutung                      |
|------|-------------------------------|
| 1    | Luftfeuchtigkeit (DHT11)      |
| 2    | Temperatur (DHT11)            |
| 3    | CO₂-Wert in ppm (SCD30)       |
| 4    | Temperatur (SCD30)            |
| 5    | Luftfeuchtigkeit (SCD30)      |


# Projektstruktur (GitLab-Repository)
```
MY_IDB_REPO/
│
├── lib/ # CircuitPython-Bibliotheken (z. B. für Sensoren, Netzwerk)
├── raspberrypi_proof_of_setup/ # zeigt ich konnte auch raspberry verwenden
├── videos # Ordner Mit den Videos zum Projekt. Leider nicht auf GitHub, aufgrund des 100 MB Limits.
├── code.py # Hauptprogramm für Feather mit Sensorlogik & Upload
├── data_analysis.ipynb # Jupyter Notebook zur Analyse der Sensordaten
├── idb_data.csv # CSV-Datei mit exportierten Messwerten von ThingSpeak
├── README.md # Projektdokumentation
└── tm1637lib.py # Bibliothek für das 4-Digit Display (TM1637)
```

# Fazit
Beim Vergleich der beiden Sensoren zeigte sich, dass sich die Temperatur- und Feuchtigkeitswerte in identischen Umgebungen teilweise deutlich unterscheiden. Das deutet darauf hin, dass mindestens einer der beiden Sensoren (**DHT11** oder der **SCD30**) ungenau misst oder leicht beschädigt ist. Trotzdem konnte das Projekt erfolgreich umgesetzt werden, und die Kombination mehrerer Sensoren hilft dabei, Messdaten kritisch zu hinterfragen und plausibel zu interpretieren. Ansonsten hat das Projekt erfolgreich funktioniert.


