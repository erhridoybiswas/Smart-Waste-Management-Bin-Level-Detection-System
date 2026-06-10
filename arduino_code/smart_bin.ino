#include <WiFi.h>
#include <ThingSpeak.h>          // You can replace with HTTP client for custom dashboard
#include <LiquidCrystal_I2C.h>

// Wi-Fi credentials
const char* ssid = "YOUR_SSID";
const char* password = "YOUR_PASS";

// ThingSpeak settings (optional, you can use custom HTTP)
unsigned long channelID = YOUR_CHANNEL_ID;
const char* apiKey = "YOUR_WRITE_API_KEY";

// Ultrasonic pins
#define TRIG_PIN 5
#define ECHO_PIN 18

// LED pins
#define GREEN_LED 13
#define YELLOW_LED 12
#define RED_LED 14

// Buzzer
#define BUZZER 27

// Bin height in cm
const float binHeight = 50.0;

WiFiClient client;
LiquidCrystal_I2C lcd(0x27, 16, 2);

void setup() {
  Serial.begin(115200);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  pinMode(GREEN_LED, OUTPUT);
  pinMode(YELLOW_LED, OUTPUT);
  pinMode(RED_LED, OUTPUT);
  pinMode(BUZZER, OUTPUT);

  lcd.init();
  lcd.backlight();

  // Connect Wi-Fi
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("WiFi connected");

  ThingSpeak.begin(client);  // initialize ThingSpeak
}

float measureDistance() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);
  long duration = pulseIn(ECHO_PIN, HIGH, 30000); // timeout 30ms
  float distance = duration * 0.034 / 2; // cm
  return distance;
}

void updateLEDs(int fillPercent) {
  digitalWrite(GREEN_LED, fillPercent <= 30);
  digitalWrite(YELLOW_LED, fillPercent > 30 && fillPercent <= 75);
  digitalWrite(RED_LED, fillPercent > 75);
}

void loop() {
  float distance = measureDistance();
  // Avoid out-of-range values
  if (distance < 0 || distance > binHeight) distance = binHeight;
  
  int fillPercent = (int)(((binHeight - distance) / binHeight) * 100);
  if (fillPercent < 0) fillPercent = 0;
  if (fillPercent > 100) fillPercent = 100;

  Serial.print("Distance: "); Serial.print(distance);
  Serial.print(" cm | Fill: "); Serial.print(fillPercent);
  Serial.println("%");

  // Update local indicators
  updateLEDs(fillPercent);

  lcd.clear();
  lcd.setCursor(0,0);
  lcd.print("Fill: ");
  lcd.print(fillPercent);
  lcd.print("%");

  if (fillPercent > 80) {
    lcd.setCursor(0,1);
    lcd.print("FULL - Alert!");
    digitalWrite(BUZZER, HIGH);
    delay(2000);
    digitalWrite(BUZZER, LOW);
  } else if (fillPercent > 50) {
    lcd.setCursor(0,1);
    lcd.print("Half Full");
  } else {
    lcd.setCursor(0,1);
    lcd.print("Empty");
  }

  // Send to ThingSpeak (field1=distance, field2=fill%)
  ThingSpeak.setField(1, distance);
  ThingSpeak.setField(2, fillPercent);
  int response = ThingSpeak.writeFields(channelID, apiKey);
  if (response == 200) {
    Serial.println("Data sent to ThingSpeak");
  } else {
    Serial.println("ThingSpeak error");
  }

  delay(15000); // send every 15 seconds
}