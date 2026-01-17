#!/usr/bin/env python3
"""
Запуск приложения Arduino Data Analyzer
"""

import sys
import os

# Добавляем директорию в путь Python
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Импортируем и запускаем основное приложение
from arduino_data_analyzer import main

if __name__ == "__main__":
    main()