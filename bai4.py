age = int(input('Nhập tuổi:'))
if(0>age or age>75): 
    print('TỪ CHỐI PHẪU THUẬT')
    exit()
Systolic_Blood_Pressure = int(input('Nhập huyết áp:'))
if(90>Systolic_Blood_Pressure or Systolic_Blood_Pressure>140): 
    print('TỪ CHỐI PHẪU THUẬT')
    exit()

Blood_Sugar = int(input('Đường huyết:'))
if(Blood_Sugar>150): 
    print('TỪ CHỐI PHẪU THUẬT')
    exit()

print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")


'''
a. Phân tích Input / Output
Biến đầu vào	Ý nghĩa	Kiểu dữ liệu
age	Tuổi bệnh nhân	int
Systolic_Blood_Pressure	Huyết áp tâm thu	int
Blood_Sugar	Đường huyết	int

Điều kiện y khoa
Tuổi phải < 75
Huyết áp tâm thu phải trong khoảng 90 → 140
Đường huyết phải < 150
Output mong đợi
Trường hợp	Kết quả
Thỏa mãn tất cả điều kiện	ĐỦ ĐIỀU KIỆN PHẪU THUẬT
Sai bất kỳ điều kiện nào	TỪ CHỐI PHẪU THUẬT
Nhập số âm hoặc dữ liệu vô lý	Dữ liệu nhập vào không hợp lệ
'''

'''
Đề xuất giải pháp
Giải pháp 1: Gộp điều kiện (Flat Logic)
Ý tưởng

Dùng toán tử logic and, or để kiểm tra toàn bộ điều kiện trong một khối if.
if age < 75 and 90 <= bp <= 140 and sugar < 150:
    print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
else:
    print("TỪ CHỐI PHẪU THUẬT")

Ưu điểm
Code ngắn gọn
Viết nhanh
Dễ kiểm tra tổng quát
Nhược điểm
Khó biết bệnh nhân trượt tiêu chí nào
Khó mở rộng khi hệ thống có nhiều điều kiện hơn


'''

'''
Giải pháp 2: Điều kiện lồng nhau (Nested If)
Ý tưởng

Kiểm tra từng điều kiện theo từng bước.

Ví dụ
if age < 75:
    if 90 <= bp <= 140:
        if sugar < 150:
            print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
Ưu điểm
Có thể thông báo lỗi chi tiết
Dễ kiểm soát logic nghiệp vụ
Phù hợp hệ thống y khoa cần độ rõ ràng cao
Nhược điểm
Code dài hơn
Nhiều cấp thụt lề

'''

'''
d. Chốt lựa chọn
Giải pháp được chọn: Nested If
Lý do

Trong hệ thống y khoa, tính rõ ràng và an toàn quan trọng hơn việc code ngắn.
Nested If giúp:

Kiểm tra từng bước rõ ràng
Thông báo chính xác lỗi của bệnh nhân
Dễ bảo trì khi thêm tiêu chí mới
Trade-off
Code dài hơn
Nhiều cấp lệnh if
Nhưng đổi lại hệ thống đáng tin cậy hơn
'''