#!/usr/bin/env python3
"""
Лабораторная работа №1 — Вариант 6
Калькулятор BMI (индекс массы тела) с классификацией.
Кроссплатформенная версия на Python.
"""

import sys
import os

def classify_bmi(bmi):
    """Классификация BMI по стандартам ВОЗ."""
    if bmi < 16:
        return "Выраженный дефицит массы тела"
    elif bmi < 18.5:
        return "Недостаточная масса тела"
    elif bmi < 25:
        return "Норма"
    elif bmi < 30:
        return "Избыточная масса тела"
    elif bmi < 35:
        return "Ожирение I степени"
    elif bmi < 40:
        return "Ожирение II степени"
    else:
        return "Ожирение III степени"

def calculate_bmi(weight, height):
    """Расчёт BMI: weight (кг) / height (м)²."""
    return weight / (height ** 2)

def main():
    print("=" * 40)
    print("КАЛЬКУЛЯТОР ИНДЕКСА МАССЫ ТЕЛА (BMI)")
    print("=" * 40)

    # Ввод данных
    if len(sys.argv) == 3:
        try:
            weight = float(sys.argv[1])
            height = float(sys.argv[2])
        except ValueError:
            print("[ERROR] Аргументы должны быть числами.")
            return
    else:
        try:
            weight = float(input("Введите вес (кг): "))
            height = float(input("Введите рост (м): "))
        except ValueError:
            print("[ERROR] Введите корректные числа.")
            return

    # Проверка на адекватность
    if weight <= 0 or weight > 500:
        print("[ERROR] Некорректный вес.")
        return
    if height <= 0 or height > 3:
        print("[ERROR] Некорректный рост.")
        return

    # Расчёт
    bmi = calculate_bmi(weight, height)
    classification = classify_bmi(bmi)

    # Вывод
    print("\n" + "─" * 40)
    print(f"Вес:         {weight:.1f} кг")
    print(f"Рост:        {height:.2f} м")
    print(f"BMI:         {bmi:.1f} кг/м²")
    print(f"Результат:   {classification}")
    print("─" * 40)

if __name__ == "__main__":
    main()