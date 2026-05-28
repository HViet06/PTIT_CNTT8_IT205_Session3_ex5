
print("KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI")
while True:
    print("\n[Nhập thông tin nhân viên]")
    while True:
        employee_id = input("1. Enter Employee ID: ").strip()
        if employee_id != "":
            break

        print("LỖI: Employee ID không được để trống!")
    while True:
        employee_name = input(
            "2. Enter Full Name: "
        ).strip()

        if employee_name != "":
            break

        print("LỖI: Full Name không được để trống!")
    while True:
        current_salary = float(
            input("3. Enter current Salary in VND: "))
        if current_salary > 0:
            break
        print("LỖI: Lương không thể là số âm hoặc bằng 0. Vui lòng nhập lại")
    while True:
        performance_score = float(
            input(
                "4. Enter Performance Score (1.0 to 5.0): "
            )
        )

        if 1.0 <= performance_score <= 5.0:
            break

        print(
            "LỖI: Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0!"
        )
    while True:
        experience_years = int(
            input("5. Enter Year of Experience: ")
        )
        if experience_years >= 0:
            break
        print("LỖI: Số năm kinh nghiệm không được âm!")


    print("E-PROFILE CẬP NHẬT")

    print(f"- ID: {employee_id}")
    print(f"- Name: {employee_name}")
    print(f"- Salary: {current_salary} VND")
    print(f"- KPI Score: {performance_score} / 5.0")
    print(f"- Experience: {experience_years} years")

    print("\nIT SYSTEM LOG")

    print(f"employee_id {type(employee_id)}")
    print(f"employee_name {type(employee_name)}")
    print(f"current_salary {type(current_salary)}")
    print(f"performance_score {type(performance_score)}")
    print(f"experience_years {type(experience_years)}")

    continue_choice = input(
        "\nDo you want to enter another employee? (y/n): ").lower().strip()
    if continue_choice == "n":
        print("\nĐang tắt Kiosk.... Tạm biệt!")
        break