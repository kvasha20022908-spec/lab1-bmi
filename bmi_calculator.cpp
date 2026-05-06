#include <iostream>
#include <string>
#include <cstdlib>

using namespace std;

string classify_bmi(double bmi) {
    if (bmi < 16)      return "Выраженный дефицит массы тела";
    if (bmi < 18.5)    return "Недостаточная масса тела";
    if (bmi < 25)      return "Норма";
    if (bmi < 30)      return "Избыточная масса тела";
    if (bmi < 35)      return "Ожирение I степени";
    if (bmi < 40)      return "Ожирение II степени";
    return "Ожирение III степени";
}

double calculate_bmi(double weight, double height) {
    return weight / (height * height);
}

int main(int argc, char* argv[]) {
    double weight, height;

    cout << "========================================" << endl;
    cout << "КАЛЬКУЛЯТОР ИНДЕКСА МАССЫ ТЕЛА (BMI)" << endl;
    cout << "========================================" << endl;

    if (argc == 3) {
        weight = atof(argv[1]);
        height = atof(argv[2]);
    } else {
        cout << "Введите вес (кг): ";
        cin >> weight;
        cout << "Введите рост (м): ";
        cin >> height;
    }

    if (weight <= 0 || weight > 500) {
        cerr << "[ERROR] Некорректный вес." << endl;
        return 1;
    }
    if (height <= 0 || height > 3) {
        cerr << "[ERROR] Некорректный рост." << endl;
        return 1;
    }

    double bmi = calculate_bmi(weight, height);
    string classification = classify_bmi(bmi);

    cout << endl;
    cout << "────────────────────────────────────────" << endl;
    cout << "Вес:         " << weight << " кг" << endl;
    cout << "Рост:        " << height << " м" << endl;
    cout << "BMI:         " << bmi << " кг/м²" << endl;
    cout << "Результат:   " << classification << endl;
    cout << "────────────────────────────────────────" << endl;

    return 0;
}