#!/usr/bin/python3
import json
import requests

BASE_URL = "http://127.0.0.1:5000/students"
RESULTS_FILE = "results.txt"


def log_step(lines, title, response):
    formatted_body = json.dumps(response.json(), ensure_ascii=False, indent=2)
    block = (
        f"=== {title} ===\n"
        f"Status: {response.status_code}\n"
        f"{formatted_body}\n"
    )
    print(block)
    lines.append(block)


def main():
    lines = []

    # 1. Отримати всіх наявних студентів (GET)
    r1 = requests.get(BASE_URL, timeout=10)
    log_step(lines, "1. GET all students", r1)

    # 2. Створити трьох студентів (POST)
    payloads = [
        {"first_name": "Олена", "last_name": "Коваленко", "age": 20},
        {"first_name": "Максим", "last_name": "Бондар", "age": 22},
        {"first_name": "Ірина", "last_name": "Шевченко", "age": 19},
    ]
    created_ids = []
    for i, payload in enumerate(payloads, start=1):
        r = requests.post(BASE_URL, json=payload, timeout=10)
        log_step(lines, f"2.{i}. POST create student", r)
        if r.status_code == 201:
            created_ids.append(r.json()["id"])

    if len(created_ids) < 3:
        raise RuntimeError(f"Expected 3 created students, got {created_ids}")

    first_id, second_id, third_id = created_ids[0], created_ids[1], created_ids[2]

    # 3. Отримати інформацію про всіх наявних студентів (GET)
    r3 = requests.get(BASE_URL, timeout=10)
    log_step(lines, "3. GET all students", r3)

    # 4. Оновити вік другого студента (PATCH)
    r4 = requests.patch(f"{BASE_URL}/{second_id}", json={"age": 25}, timeout=10)
    log_step(lines, f"4. PATCH student {second_id} age", r4)

    # 5. Отримати інформацію про другого студента (GET)
    r5 = requests.get(f"{BASE_URL}/{second_id}", timeout=10)
    log_step(lines, f"5. GET student {second_id}", r5)

    # 6. Оновити ім'я, прізвище та вік третього студента (PUT)
    r6 = requests.put(
        f"{BASE_URL}/{third_id}",
        json={"first_name": "Ірина-Марія", "last_name": "Ткаченко", "age": 21},
        timeout=10,
    )
    log_step(lines, f"6. PUT update student {third_id}", r6)

    # 7. Отримати інформацію про третього студента (GET)
    r7 = requests.get(f"{BASE_URL}/{third_id}", timeout=10)
    log_step(lines, f"7. GET student {third_id}", r7)

    # 8. Отримати всіх наявних студентів (GET)
    r8 = requests.get(BASE_URL, timeout=10)
    log_step(lines, "8. GET all students", r8)

    # 9. Видалити першого користувача (DELETE)
    r9 = requests.delete(f"{BASE_URL}/{first_id}", timeout=10)
    log_step(lines, f"9. DELETE student {first_id}", r9)

    # 10. Отримати всіх наявних студентів (GET)
    r10 = requests.get(BASE_URL, timeout=10)
    log_step(lines, "10. GET all students", r10)

    with open(RESULTS_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"Результати збережено у {RESULTS_FILE}")


if __name__ == "__main__":
    main()