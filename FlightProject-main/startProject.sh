#!/bin/bash

GREEN='\033[0;32m'
NC='\033[0m'

echo -e "${GREEN}=========================================="
echo "CMPE331 - BACKEND SERVISLERI BASLATILIYOR (macOS)"
echo "=========================================="
echo -e "${NC}"

# Start each service in a new terminal tab
open_terminal_tab() {
    osascript -e "tell application \"Terminal\" to do script \"$1\""
}

PROJECT_DIR=$(pwd)

# 1. FLIGHT & PASSENGER API (Port 8000)
echo "[1/3] Flight API (Port 8000) aciliyor..."
CMD1="cd '$PROJECT_DIR/FlightProject-main/passenger_flight/flight_info_project' && source '$PROJECT_DIR/venv/bin/activate' && python manage.py runserver 8000"
open_terminal_tab "$CMD1"

# 2. MAIN SYSTEM (Port 8001)
echo "[2/3] Main System (Port 8001) aciliyor..."
CMD2="cd '$PROJECT_DIR/FlightProject-main/Main_System' && source '$PROJECT_DIR/venv/bin/activate' && python manage.py runserver 8001"
open_terminal_tab "$CMD2"

# 3. CREW API (Port 8002)
echo "[3/3] Crew API (Port 8002) aciliyor..."
CMD3="cd '$PROJECT_DIR/FlightProject-main/pilot_cabin/flight_roster_project' && source '$PROJECT_DIR/venv/bin/activate' && python manage.py runserver 8002"
open_terminal_tab "$CMD3"

echo -e "${GREEN}=========================================="
echo "TUM SISTEMLER AKTIF!"
echo -e "==========================================${NC}"
