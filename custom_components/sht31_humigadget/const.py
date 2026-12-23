"""Constants for Sensirion SHT31 Smart Gadget integration."""

DOMAIN = "sht31_humigadget"
DEFAULT_NAME = "SHT31 Smart Gadget"
# Default polling interval in seconds (15 minutes). The gadget runs on a
# CR2032 coin cell and every poll is a full BLE connection, so polling every
# minute (the previous default) drains the battery for no real benefit:
# indoor temperature and humidity change slowly.
DEFAULT_SCAN_INTERVAL = 900

# Default battery read interval in seconds (120 minutes). The battery level
# changes over weeks, so reading it on every poll is wasted radio time.
# Between battery reads the last known level is reported.
DEFAULT_BATTERY_INTERVAL = 7200

# Upper bound for the failure backoff: after consecutive failed polls the
# interval doubles each time, up to this many seconds (2 hours).
MAX_BACKOFF_INTERVAL = 7200

CONF_MAC = "mac"
CONF_NAME = "name"
CONF_SCAN_INTERVAL = "scan_interval"
CONF_BATTERY_INTERVAL = "battery_interval"

# Sensirion Smart Humigadget GATT Service & Characteristic UUIDs
# Temperature Service & Characteristic (Float32 Little-Endian)
TEMP_SERVICE_UUID = "00002234-b38d-4985-720e-0f993a68ee41"
TEMP_CHAR_UUID    = "00002235-b38d-4985-720e-0f993a68ee41"

# Humidity Service & Characteristic (Float32 Little-Endian)
HUM_SERVICE_UUID  = "00001234-b38d-4985-720e-0f993a68ee41"
HUM_CHAR_UUID     = "00001235-b38d-4985-720e-0f993a68ee41"

# Battery Service & Characteristic (uint8 percentage)
BATT_SERVICE_UUID = "0000180f-0000-1000-8000-00805f9b34fb"
BATT_CHAR_UUID    = "00002a19-0000-1000-8000-00805f9b34fb"
