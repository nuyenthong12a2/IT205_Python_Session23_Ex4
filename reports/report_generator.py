import datetime as dt 
import colorama 
from utils.score_utils import calculate_average, classify_student # Kiểu import 2: from ... import

# Khởi tạo colorama
colorama.init(autoreset=True)

def display_student_scores(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    print("--- DANH SÁCH ĐIỂM SINH VIÊN ---")
    for i, record in enumerate(records, 1):
        scores = record["scores"]
        avg = calculate_average(scores)
        classification = classify_student(avg)
        
        print(f"{i}. [{record['student_id']}] {record['name']} | Điểm: {scores} | ĐTB: {avg:.2f} - {classification}")
    print("-" * 33)

def export_learning_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    total_students = len(records)
    passed_students = 0
    
    for record in records:
        avg = calculate_average(record["scores"])
        if avg >= 5.0:
            passed_students += 1
            
    needs_improvement = total_students - passed_students
    
    # Hiển thị terminal
    print("--- XUẤT BÁO CÁO HỌC TẬP ---")
    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số sinh viên đạt yêu cầu: {passed_students}")
    print(f"Số sinh viên cần cải thiện: {needs_improvement}")
    
    # Ghi file với datetime
    current_time = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open("learning_report.txt", "w", encoding="utf-8") as file:
        file.write("--- BÁO CÁO HỌC TẬP ---\n")
        file.write(f"Thời gian tạo: {current_time}\n")
        file.write(f"Tổng số sinh viên: {total_students}\n")
        file.write(f"Số sinh viên đạt yêu cầu: {passed_students}\n")
        file.write(f"Số sinh viên cần cải thiện: {needs_improvement}\n")
        
    # In màu xanh lá thông báo thành công
    print(colorama.Fore.GREEN + ">> Đã xuất báo cáo ra file learning_report.txt")