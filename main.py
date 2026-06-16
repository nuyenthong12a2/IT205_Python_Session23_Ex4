from data.students import student_records
from reports.report_generator import display_student_scores, export_learning_report
from utils.string_utils import normalize_student_names
from utils.random_utils import generate_assignment_code

def main():
    while True:
        print("\n===== HỆ THỐNG TIỆN ÍCH HỌC TẬP RIKKEI ACADEMY =====")
        print("1. Xem danh sách sinh viên và điểm trung bình")
        print("2. Chuẩn hóa tên sinh viên")
        print("3. Sinh mã bài tập ngẫu nhiên")
        print("4. Xuất báo cáo học tập")
        print("5. Thoát chương trình")
        print("====================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        
        if not choice.isdigit() or not (1 <= int(choice) <= 5):
            print("Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 5.")
            continue
            
        choice = int(choice)
        
        if choice == 1:
            display_student_scores(student_records)
        elif choice == 2:
            normalize_student_names(student_records)
        elif choice == 3:
            generate_assignment_code()
        elif choice == 4:
            export_learning_report(student_records)
        elif choice == 5:
            print("Kết thúc chương trình !")
            break

if __name__ == "__main__":
    main()