// Display test: ESP32-S3 SuperMini + 2.4" ST7789V (240 x 320), pins from COMPONENTS.md.
// Shows colour fills, a gradient, a border/corner check and a live counter.
// If colours look inverted, flip cfg.invert. If the image is shifted or wrapped,
// adjust offset_x / offset_y. If it stays white or blank, see the notes at the bottom.
#define LGFX_USE_V1
#include <LovyanGFX.hpp>

class LGFX : public lgfx::LGFX_Device {
  lgfx::Panel_ST7789 _panel;
  lgfx::Bus_SPI _bus;
  lgfx::Light_PWM _light;

 public:
  LGFX() {
    {
      auto cfg = _bus.config();
      cfg.spi_host = SPI2_HOST;
      cfg.spi_mode = 0;
      cfg.freq_write = 40000000;
      cfg.pin_sclk = 9;   // SCL
      cfg.pin_mosi = 12;  // SDA
      cfg.pin_miso = -1;  // SDO not connected
      cfg.pin_dc = 10;    // RS
      _bus.config(cfg);
      _panel.setBus(&_bus);
    }
    {
      auto cfg = _panel.config();
      cfg.pin_cs = 11;
      cfg.pin_rst = -1;  // reset by R4 + C13 at power-on
      cfg.pin_busy = -1;
      cfg.panel_width = 240;
      cfg.panel_height = 320;
      cfg.offset_x = 0;
      cfg.offset_y = 0;
      cfg.invert = true;  // most ST7789 panels need this
      cfg.rgb_order = false;
      cfg.readable = false;  // no MISO
      _panel.config(cfg);
    }
    {
      auto cfg = _light.config();
      cfg.pin_bl = 13;  // Q1 gate: high = backlight on
      cfg.invert = false;
      cfg.freq = 12000;
      cfg.pwm_channel = 7;
      _light.config(cfg);
      _panel.setLight(&_light);
    }
    setPanel(&_panel);
  }
};

static LGFX tft;

static void fillStep(uint32_t colour, const char* name) {
  tft.fillScreen(colour);
  tft.setTextColor(colour == TFT_WHITE || colour == TFT_YELLOW ? TFT_BLACK : TFT_WHITE);
  tft.setTextDatum(middle_center);
  tft.drawString(name, tft.width() / 2, tft.height() / 2);
  Serial.println(name);
  delay(700);
}

void setup() {
  Serial.begin(115200);
  delay(500);
  Serial.println("Display test");

  tft.init();
  tft.setBrightness(255);
  tft.setRotation(0);
  tft.setTextSize(2);

  fillStep(TFT_RED, "RED");
  fillStep(TFT_GREEN, "GREEN");
  fillStep(TFT_BLUE, "BLUE");
  fillStep(TFT_WHITE, "WHITE");
  fillStep(TFT_BLACK, "BLACK");

  // Horizontal gradient bars: banding or wrong colours show up here.
  const int w = tft.width(), h = tft.height();
  for (int x = 0; x < w; x++) {
    uint8_t v = x * 255 / (w - 1);
    tft.fillRect(x, 0, 1, h / 4, tft.color565(v, 0, 0));
    tft.fillRect(x, h / 4, 1, h / 4, tft.color565(0, v, 0));
    tft.fillRect(x, h / 2, 1, h / 4, tft.color565(0, 0, v));
    tft.fillRect(x, 3 * h / 4, 1, h / 4, tft.color565(v, v, v));
  }
  delay(1500);

  // Edge and corner check: all four border sides and corner markers should be visible.
  tft.fillScreen(TFT_BLACK);
  tft.drawRect(0, 0, w, h, TFT_WHITE);
  tft.fillRect(0, 0, 20, 20, TFT_RED);
  tft.fillRect(w - 20, 0, 20, 20, TFT_GREEN);
  tft.fillRect(0, h - 20, 20, 20, TFT_BLUE);
  tft.fillRect(w - 20, h - 20, 20, 20, TFT_YELLOW);
  tft.drawLine(0, 0, w - 1, h - 1, TFT_CYAN);
  tft.drawLine(w - 1, 0, 0, h - 1, TFT_MAGENTA);
  delay(1500);

  // Backlight fade (checks Q1 and the PWM on GPIO 13).
  for (int b = 255; b >= 0; b -= 5) { tft.setBrightness(b); delay(8); }
  for (int b = 0; b <= 255; b += 5) { tft.setBrightness(b); delay(8); }

  tft.fillScreen(TFT_BLACK);
  tft.setTextDatum(top_left);
  tft.setTextColor(TFT_WHITE, TFT_BLACK);
  tft.drawString("ST7789V test OK", 10, 10);
}

void loop() {
  static uint32_t n = 0;
  tft.setTextColor(TFT_GREEN, TFT_BLACK);
  tft.drawString("uptime: " + String(millis() / 1000) + " s  ", 10, 40);
  tft.drawString("count:  " + String(n++) + "    ", 10, 70);
  delay(250);
}

// Troubleshooting
//  - Backlight on but screen white/blank: the reset did not work. Join pad IO3 to the RST pad
//    (see COMPONENTS.md), or set cfg.pin_rst = 3 here. Check R4, C13 and the VCC pad.
//  - No backlight: check Q1, R1, R2 and GPIO 13, and that the FPC K pad goes to R1 -> Q1 drain.
//  - Garbled picture: check SCL/SDA/RS/CS pads and reflow the FPC contacts.
//  - Colours inverted: set cfg.invert = false. Red and blue swapped: set cfg.rgb_order = true.
//  - Strip of noise at one edge or image shifted: adjust offset_x / offset_y.
