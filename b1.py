from abc import ABC, abstractmethod

class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, emp_code, name):
        self._emp_code = emp_code
        self._name = name.strip().upper()
        self.__working_hours = 0

    @property
    def emp_code(self):
        return self._emp_code

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value.strip().upper()

    @property
    def working_hours(self):
        return self.__working_hours

    def add_working_hours(self, hours):
        if hours <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        self.__working_hours += hours

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

    @staticmethod
    def validate_employee_code(emp_code):
        return len(emp_code) == 10 and emp_code.startswith("RKE")

    @classmethod
    def update_base_salary_rate(cls, new_rate):
        cls.base_salary_rate = new_rate

    def __add__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours + other.working_hours

    def __lt__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours

class Lecturer(BaseEmployee):
    def __init__(self, emp_code, name):
        super().__init__(emp_code, name)
        self.teaching_slots = 0

    def conduct_class(self):
        self.teaching_slots += 1
        self.add_working_hours(2)

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.teaching_slots * 500000)

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        print(f"[Lecturer KPI] Đã cập nhật tiến độ giảng dạy: Đạt {progress}% KPI.")

class AdmissionStaff(BaseEmployee):
    def __init__(self, emp_code, name, kpi_target=100000000):
        super().__init__(emp_code, name)
        self.revenue_generated = 0
        self.kpi_target = kpi_target

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.revenue_generated * 0.05)

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        self.revenue_generated += progress

class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, emp_code, name):
        super().__init__(emp_code, name)
        AdmissionStaff.__init__(self, emp_code, name)

    def calculate_salary(self):
        base_and_lecture = Lecturer.calculate_salary(self)
        commission = self.revenue_generated * 0.05
        return base_and_lecture + commission

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        AdmissionStaff.update_kpi(self, progress)

class VietcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,} VND tới nhân sự {employee.emp_code}.")

class TechcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống TCB Business]: Kết nối an toàn qua API Partner thành công.")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(f"Ngân hàng Techcombank đã chuyển khoản: {amount:,} VND tới nhân sự {employee.name} ({employee.emp_code}).")

def execute_payroll(payment_service, employee, amount):
    if not hasattr(payment_service, "transfer_salary") or not callable(getattr(payment_service, "transfer_salary")):
        raise AttributeError("Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật")
    payment_service.transfer_salary(employee, amount)

def main():
    employees = []
    current_employee = None

    def func_recruitment():
        nonlocal current_employee
        print("\n--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
        print("1. Lecturer (Giảng viên chuyên trách)")
        print("2. Admission Staff (Nhân viên Tuyển sinh)")
        print("3. Hybrid Manager (Quản lý kiêm Giảng dạy)")
        type_choice = input("Chọn loại nhân sự (1-3): ")
        emp_code = input("Nhập mã nhân sự 10 ký tự: ")
        
        if not BaseEmployee.validate_employee_code(emp_code):
            print("Mã nhân sự không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng RKE.")
            return

        name = input("Nhập họ và tên: ")
        
        match type_choice:
            case "1":
                emp = Lecturer(emp_code, name)
                print(f"Tuyển dụng Giảng viên thành công!\nTên nhân sự: {emp.name}")
            case "2":
                emp = AdmissionStaff(emp_code, name)
                print(f"Tuyển dụng Nhân viên Tuyển sinh thành công!\nTên nhân sự: {emp.name}")
            case "3":
                emp = HybridManager(emp_code, name)
                print(f"Tuyển dụng Hybrid Manager thành công!\nTên nhân sự: {emp.name}")
            case _:
                print("Lựa chọn không hợp lệ.")
                return
        
        employees.append(emp)
        current_employee = emp

    def func_view_info():
        if not current_employee:
            print("Chưa có nhân sự nào được chọn hoặc khởi tạo trong hệ thống!")
            return
        print("\n--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
        print(f"Loại nhân sự: {type(current_employee).__name__}")
        print(f"Tổ chức: {current_employee.company_name}")
        print(f"Mã nhân sự: {current_employee.emp_code}")
        print(f"Họ và tên: {current_employee.name}")
        print(f"Số giờ làm việc: {current_employee.working_hours} giờ")
        
        if isinstance(current_employee, Lecturer):
            print(f"Số ca đã dạy: {current_employee.teaching_slots} ca")
        if isinstance(current_employee, AdmissionStaff):
            print(f"Doanh số mang về: {current_employee.revenue_generated:,} VND")
            
        print(f"Thứ tự kế thừa (MRO): {[cls.__name__ for cls in type(current_employee).__mro__]}")

    def func_update_kpi():
        if not current_employee:
            print("Chưa có nhân sự nào được chọn hoặc khởi tạo trong hệ thống!")
            return
        print("\n--- GHI NHẬN CÔNG NHẬT & HIỆU SUẤT ---")
        print("1. Ghi nhận tham gia đứng lớp (Chỉ dành cho Giảng viên/Hybrid)")
        print("2. Cập nhật tiến độ KPI / Doanh số")
        task_choice = input("Chọn tác vụ (1-2): ")
        
        try:
            match task_choice:
                case "1":
                    if isinstance(current_employee, Lecturer):
                        current_employee.conduct_class()
                        print(f"Ghi nhận thành công! Thầy/Cô đã hoàn thành thêm 1 ca dạy.")
                        print(f"Số ca dạy hiện tại: {current_employee.teaching_slots} ca.")
                        print(f"Số giờ làm việc tích lũy: +2 giờ (Hiện tại: {current_employee.working_hours} giờ).")
                    else:
                        print("Tác vụ thất bại! Nhân sự này không có chức năng giảng dạy.")
                case "2":
                    val = float(input("Nhập giá trị tiến độ hoặc doanh số mới mang về: "))
                    current_employee.update_kpi(val)
                    print("\nCập nhật KPI thành công!")
                    if isinstance(current_employee, AdmissionStaff):
                        print(f"Doanh số tích lũy mới: {current_employee.revenue_generated:,} VND.")
                case _:
                    print("Lựa chọn không đúng tác vụ.")
        except ValueError as e:
            print(f"Lỗi nhập liệu: {e}")

    def func_calculate_salary():
        if not current_employee:
            print("Chưa có nhân sự nào được chọn hoặc khởi tạo trong hệ thống!")
            return
        total_salary = current_employee.calculate_salary()
        print("\n--- CHI TIẾT QUỸ LƯƠNG NHÂN SỰ ---")
        print(f"Nhân sự: {current_employee.name} (Loại: {type(current_employee).__name__})")
        print(f"Mức lương cơ sở hệ thống: {current_employee.base_salary_rate:,} VND")
        print(f"Số giờ làm việc tích lũy: {current_employee.working_hours} giờ")
        print(f"Tổng lương thực nhận tháng này: {total_salary:,} VND")

    def func_operator_overloading():
        if not current_employee:
            print("Chưa có nhân sự nào được chọn hoặc khởi tạo trong hệ thống!")
            return
        if len(employees) < 2:
            print("Hệ thống cần ít nhất 2 nhân sự để thực hiện so sánh và cộng gộp giờ công!")
            return
        
        print("\nDanh sách nhân sự hiện có:")
        for idx, emp in enumerate(employees):
            print(f"{idx}. {emp.emp_code} - {emp.name} (Giờ công: {emp.working_hours})")
        
        try:
            target_idx = int(input("Chọn số thứ tự nhân sự đối ứng (B): "))
            if target_idx < 0 or target_idx >= len(employees):
                print("Lựa chọn nằm ngoài danh sách.")
                return
            
            emp_b = employees[target_idx]
            print("\n--- ĐỒNG BỘ & SO SÁNH GIỜ CÔNG (OPERATOR OVERLOADING) ---")
            print(f"Nhân sự hiện tại (A): {current_employee.name} (Giờ công: {current_employee.working_hours} giờ)")
            print(f"Nhân sự đối ứng (B): {emp_b.name} (Giờ công: {emp_b.working_hours} giờ)")
            
            is_less = current_employee < emp_b
            comp_result = "ÍT HƠN" if is_less else "KHÔNG ÍT HƠN"
            print(f"[Kết quả So sánh (__lt__)]: Giờ công cống hiến của nhân sự A {comp_result} nhân sự B.")
            
            total_hours = current_employee + emp_b
            print(f"[Kết quả Tổng hợp (__add__)]: Tổng số giờ làm việc của cả 2 nhân sự là: {total_hours} giờ.")
        except Exception as e:
            print(f"Đã xảy ra lỗi khi tính toán Overloading: {e}")

    def func_duck_typing():
        if not current_employee:
            print("Chưa có nhân sự nào được chọn hoặc khởi tạo trong hệ thống!")
            return
        print("\n--- CHI TRẢ LƯƠNG QUA CỔNG ĐỐI TÁC TRUNG GIAN ---")
        print("1. Chi trả qua tài khoản Doanh nghiệp Vietcombank")
        print("2. Chi trả qua tài khoản Doanh nghiệp Techcombank")
        print("3. Giả lập cổng thanh toán lỗi (Kiểm tra bẫy dữ liệu)")
        bank_choice = input("Chọn cổng ngân hàng (1-3): ")
        
        try:
            amount = current_employee.calculate_salary()
            match bank_choice:
                case "1":
                    service = VietcombankCorporateService()
                    execute_payroll(service, current_employee, amount)
                case "2":
                    service = TechcombankCorporateService()
                    execute_payroll(service, current_employee, amount)
                case "3":
                    class FakeInvalidService: pass
                    service = FakeInvalidService()
                    execute_payroll(service, current_employee, amount)
                case _:
                    print("Lựa chọn không hợp lệ.")
        except AttributeError as e:
            print(f"[Bẫy dữ liệu thành công] AttributeError: {e}")

    while True:
        print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
        print("1. Tuyển dụng nhân sự mới (Chọn loại hợp đồng nhân sự)")
        print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
        print("3. Ghi nhận công nhật & Cập nhật KPI (Tính đa hình)")
        print("4. Tổng hợp quỹ lương và ngân sách chi trả")
        print("5. Kiểm tra gộp giờ làm việc & So sánh hiệu suất (Overloading)")
        print("6. Giải ngân lương qua Cổng thanh toán đối tác (Duck Typing)")
        print("7. Thoát chương trình")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-7): ")
        
        match choice:
            case "1": func_recruitment()
            case "2": func_view_info()
            case "3": func_update_kpi()
            case "4": func_calculate_salary()
            case "5": func_operator_overloading()
            case "6": func_duck_typing()
            case "7":
                print("Cảm ơn đã sử dụng hệ thống Quản lý Nhân sự Rikkei Education Pro!")
                break
            case _:
                print("Lựa chọn không đúng, vui lòng nhập từ 1 đến 7.")

if __name__ == "__main__":
    try:
        print("--- Thử nghiệm bẫy 1 (Khởi tạo lớp trừu tượng) ---")
        base = BaseEmployee("RKE1111111", "Test Error")
    except TypeError as e:
        print(f"Hệ thống bảo vệ thành công! Lỗi: {e}\n")
        
    main()