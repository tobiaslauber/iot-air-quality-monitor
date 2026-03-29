# Write your code here :-)

import time
import board
import busio
import digitalio
import rtc
import adafruit_dht
import adafruit_ntp
import tm1637lib
import adafruit_requests as requests

import adafruit_scd30

from os import getenv
from adafruit_esp32spi import adafruit_esp32spi
import adafruit_connection_manager

# Wi-Fi credentials
ssid = "" # enter your Wi-Fi SSID here
password = "" # enter your Wi-Fi password here

# ThingSpeak HTTP API setup
write_api_key = "S4X9GFX0AWLVWRJE"
thingspeak_url = "https://api.thingspeak.com/update"

# FeatherWing ESP32 SPI pins
esp32_cs = digitalio.DigitalInOut(board.D13)
esp32_ready = digitalio.DigitalInOut(board.D11)
esp32_reset = digitalio.DigitalInOut(board.D12)
spi = busio.SPI(board.SCK, board.MOSI, board.MISO)

esp = adafruit_esp32spi.ESP_SPIcontrol(spi, esp32_cs, esp32_ready, esp32_reset)

# Connect to Wi-Fi
print("Connecting to Wi-Fi...")
while not esp.is_connected:
    try:
        esp.connect_AP(ssid, password)
    except Exception as e:
        print("Retrying Wi-Fi:", e)
        time.sleep(2)
print("Connected to", esp.ap_info.ssid)

# Set up networking
pool = adafruit_connection_manager.get_radio_socketpool(esp)
ssl_context = adafruit_connection_manager.get_radio_ssl_context(esp)
requests = requests.Session(pool, ssl_context)

# Sync time using NTP (USA Eastern Time)
ntp = adafruit_ntp.NTP(pool, tz_offset=-4)
rtc.RTC().datetime = ntp.datetime

# Display setup on D5/D6
display = tm1637lib.Grove4DigitDisplay(board.D5, board.D6)
colon = True

# DHT11 sensor on Grove D4 (board.D9)
dht = adafruit_dht.DHT11(board.D9)

# LED setup (A2 for Grove LED)
led = digitalio.DigitalInOut(board.A2)
led.direction = digitalio.Direction.OUTPUT

# Setup I2C
i2c = busio.I2C(board.SCL, board.SDA)
scd = adafruit_scd30.SCD30(i2c)

def upload_to_thingspeak(temp, humid, co2, temp2, humid2):
    url = f"{thingspeak_url}?api_key={write_api_key}&field1={humid}&field2={temp}&field3={co2:.1f}&field4={temp2:.1f}&field5={humid2:.1f}&status=HTTP"
    try:
        r = requests.get(url)
        print("Upload status code:", r.status_code)
        print("ThingSpeak response:", r.text)
        r.close()
    except Exception as e:
        print("Upload failed:", e)

# Loop
last_upload = 0
while True:
    now = time.monotonic()

    # Show time
    t = time.localtime()
    display.show("{:02d}{:02d}".format(t.tm_hour, t.tm_min))
    display.set_colon(colon)
    colon = not colon

    try:
        temp = dht.temperature
        humid = dht.humidity
        print("Temperature: {:.1f} °C  Humidity: {} %".format(temp, humid))


        # LED logic here
        led.value = temp >= 27.0

    except RuntimeError as e:
        print("Sensor error:", e)
        time.sleep(2)
        continue

    # Read from SCD30 (I2C CO₂ sensor)
    co2 = scd.CO2
    temp2 = scd.temperature
    humid2 = scd.relative_humidity

    print("CO₂: {:.1f} ppm | Temp2: {:.1f} °C | Humid2: {:.1f} %".format(co2, temp2, humid2))

    # Upload every 15 seconds
    if now - last_upload > 15:
        upload_to_thingspeak(temp, humid, co2, temp2, humid2)
        last_upload = now

    time.sleep(1)



